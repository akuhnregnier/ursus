# 0-1 / write


**1. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; find . -type f | sort; cat product/accounts/*.md product/accounts/**/*.md 2>/dev/null; ls /work/handoff
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (86KB). Full output saved to: /root/.claude/projects/-work-shelfie/ca97e296-97fb-49d5-8e9e-0e10c4500b4a/tool-results/bkd6ef356.txt

Preview (start and end):
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
[… 84.1KB omitted …]
Signing out removes the session and everything the app had cached of the person's data even when the server call fails.

Why: The next person at the same browser must not see the previous person's data.

#### The session is renewed in the background

While the app is open it renews the session after about 60 percent of the token's remaining life, at the earliest after 30 seconds.
It recalculates this when the window gets focus, becomes visible or comes back online.

#### Failed renewals are retried

A background renewal that fails for another reason than 401, such as being offline, is tried again after 1, 2, 3, 4 and 5 minutes and then left until the person returns to the window or the connection comes back.

#### An expired token does not interrupt a request

A request answered 401 is repeated once after renewing the session.
If renewing fails or the repeat is again 401, the app drops the session and reloads at the login page, remembering the current page as redirect target.

#### Signing out reaches other tabs

When the session cookie is removed in one tab, other open tabs of the app also treat the person as signed out, and a renewed token is taken over by them.

#### Logout in the header

The header shows Logout to signed-in people and Login to others.
Logout leads to the login page with direct=1, so automatic external or proxy sign-in does not sign the person straight back in; where the identity provider's session is ended too, the browser goes to the provider instead.
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; find product/accounts -type f | sort | xargs wc -c
````
<details><summary>result, 6278 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [3778 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product; cat general*.md accounts/general.md accounts/administration/general.md accounts/users/general.md accounts/administration/ai-and-first-time-setup.md accounts/administration/scheduled-tasks.md
````
<details><summary>result, 29310 chars</summary>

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

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is 
... [26810 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/administration/backups-and-maintenance.md"
}
````
<details><summary>result, 14483 chars</summary>

````
1	# Backups and maintenance
2	
3	## Rules
4	
5	### New files for download are named by their time
6	
7	The name of any further file that the administration offers for download starts with its time in UTC, so that sorting by name sorts by age.
8	Nothing else about the installation is in the name.
9	
10	### Only one job on the whole installation runs at a time
11	
12	While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
13	People clicked again on a slow button and two jobs worked on the same files.
14	
15	### Secret settings are shown only as set or not set
16	
17	A password, key or secret added from now on to what the administration shows about the configuration appears only as true or false, never in full or in part.
18	Screenshots of that page end up in bug reports.
19	
20	### One bad file does not stop a maintenance action
21	
22	A maintenance action added from now on that cannot handle a file carries on with the rest and names each such file, as a path relative to the data directory, in failed.
23	One locked file used to leave people not knowing what had been done.
24	
25	### Backups and restore
26	
27	Administrators save the whole installation to an archive and restore it from one.
28	
29	#### A backup holds the whole database and the data directory
30	
31	A backup is a zip with the content of every database table as database.json, the same format for SQLite and PostgreSQL, and the files of the data directory.
32	Zip files, logs, the SQLite database file and files directly in a backups or temp folder are left out.
33	It contains the installation's secret.
34	
35	#### Administrators list, upload and delete backups
36	
37	Backups are listed newest first with date and size.
38	An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
39	No name given for upload, download, delete or restore reaches a file outside the backup folder.
40	
41	#### A backup is downloaded with a short-lived file token
42	
43	An administrator gets a token for one backup, valid for 30 minutes; whoever holds it can download that file.
44	The download serves only files among the backups and group exports, and no other kind of token works.
45	
46	#### Restoring replaces the installation with the backup
47	
48	A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, 
... [11983 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/administration/managing-users-and-households.md"
}
````
<details><summary>result, 15427 chars</summary>

````
1	# Managing users and households
2	
3	## Rules
4	
5	### What an administrator does to a household is visible there
6	
7	With every new call by which an administrator changes something in a household that isn't their own, those who may manage it can see what and when.
8	
9	### The last administrator stays
10	
11	Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
12	An installation without one could only be repaired in the database.
13	
14	### A missing entry is reported as a missing user
15	
16	Opening the edit page of a user, group or household that does not exist shows the notice "User not found", also for groups and households, and no form.
17	
18	### Field errors do not stop saving
19	
20	Saving an edited user, group or household, and creating a household, sends the request even when a field shows an error.
21	What is accepted is decided by the server.
22	
23	### Manage groups, households and users
24	
25	Administrators set up and remove the groups, households and users of the installation.
26	
27	#### Groups hold households, households hold users
28	
29	The installation has groups; a group has households; every user belongs to one household of one group.
30	Group and household names are not empty.
31	A group or household that still has users cannot be deleted: the answer is 400.
32	
33	#### A new group comes with preferences and a default household
34	
35	When an administrator creates a group, it has its preferences and exactly one household, named as the configured default household.
36	
37	#### A new household takes its privacy from its group
38	
39	When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
40	
41	#### Editing a group or household changes its name and settings only
42	
43	An administrator's edit of a group changes its name, preferences and AI provider settings; of a household, its name and preferences.
44	A household stays in its group.
45	Parts left out, and an empty name, change nothing.
46	
47	#### An administrator creates users who can sign in
48	
49	When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash.
50	A username or e-mail already in use answers 409.
51	
52	#### Administrators cannot remove their own admin right
53	
54	When administra
... [12927 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/users/accounts-and-profiles.md"
}
````
<details><summary>result, 9174 chars</summary>

````
1	# Accounts and profiles
2	
3	## Rules
4	
5	### Nobody raises their own rights
6	
7	No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.
8	
9	### The user routes act only on one's own account
10	
11	Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators.
12	Administrators change other accounts through /api/admin/users.
13	
14	### A new way to change one's address asks for the password
15	
16	Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one.
17	People lost accounts through a tablet left signed in in the kitchen.
18	
19	### An uploaded picture is upright and carries no metadata
20	
21	Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it.
22	Portraits lay on their side, and phone photos told where the family lives.
23	
24	### User account: who someone is and what they may do
25	
26	An account belongs to one group and one household of that group.
27	Its username and its email address are unique in the installation.
28	It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie.
29	Its permissions are: administrator, manage household, manage group, invite, organize.
30	An administrator always has all of them.
31	
32	### Profiles and account management
33	
34	A user's own profile and picture, and what administrators do with all accounts.
35	
36	#### Users read and edit their own profile
37	
38	/api/users/self returns the signed-in user with the names of their API tokens.
39	PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.
40	
41	#### Users have a profile picture
42	
43	A new account gets one of the default pictures.
44	A user can upload a picture for their own account only; it is stored as WebP.
45	Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.
46	
47	#### Administrators manage the accounts of all groups
48	
49	Only administrators use /api/admin/users.
50	They list, create, change and delete acco
... [6674 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/accounts/users; cat external-sign-in.md passwords-and-api-tokens.md registration.md
````
<details><summary>result, 17331 chars</summary>

````
# Signing in through other services

## Rules

### Accounts created by external sign-in start without household permissions

An account created at a first LDAP, OIDC or reverse proxy sign-in lands in the default group and household without the invite, manage or organize permissions.
Only an LDAP admin filter or an OIDC admin group makes it an administrator, which brings all permissions.

### What the provider overwrites cannot be edited

A field that each LDAP or OIDC sign-in takes from the provider is refused with 403 by every further call that would change it for such an account, with a sentence in detail.message saying where to change it.
Edits that vanished at the next sign-in looked like a bug.

### A provider picture never stops a sign-in

Whatever goes wrong while fetching, reading or storing the OIDC picture, including a malformed value, a refused address or an undecodable image, the sign-in succeeds and the previous picture stays.

Why: The claim may be edited by the users themselves at some providers.

### External sign-in

Signing in through a directory, an OIDC provider or a trusted reverse proxy, each only when configured.

#### An OIDC sign-in adopts an existing account only by a verified email

OIDC sign-in takes over a matching existing account whatever its sign-in method.
It is refused unless the provider marks the email as verified, except where the administrator turned OIDC_REQUIRES_EMAIL_VERIFICATION off.

Why: A provider that lets people assert any address would otherwise let them sign in as somebody else.

#### Signing in against an LDAP directory

With LDAP configured, the password form checks unknown names and LDAP accounts against the directory; Mealie accounts keep their own password.
The name is taken literally in the search, which must find exactly one entry within the user filter, and an empty password is refused.
A first sign-in creates an account in the default group and household from the directory's id, name and mail.
With an admin filter set, each sign-in grants or removes administrator accordingly.

#### Signing in through an OIDC provider

/api/auth/oauth sends the browser to the provider, with PKCE, and the callback signs in.
Name, email and the user claim (default email) are required, taken from the ID token or else from the userinfo endpoint.
The user claim is matched against username or email.
Where a user or admin group is configured, only members of one of them get in, and the admin group, if set, grants or removes
... [14831 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/users/sign-in-and-sessions.md"
}
````
<details><summary>result, 13581 chars</summary>

````
1	# Sign-in and sessions
2	
3	## Rules
4	
5	### What the session cookie carries
6	
7	Every sign-in and refresh delivers the session cookie with path / and SameSite=Lax unless the client is embedded.
8	
9	### Signing in, tokens and passwords
10	
11	Password sign-in, the session it starts, API tokens, lockout and changing or resetting a password.
12	
13	#### Remember-me keeps the cookie, it does not lengthen the session
14	
15	Remember-me only decides whether the session cookie outlives the browser session.
16	Every session token lasts TOKEN_TIME either way, and a refresh keeps the choice.
17	
18	Why: When remember-me widened the token lifetime, the checkbox did nothing wherever TOKEN_TIME was already longer.
19	
20	#### Sign in with username or email and password
21	
22	Posting credentials to /api/auth/token with a username or an email address, in any letter case, and the right password returns a bearer token with its lifetime in seconds.
23	A wrong password or an unknown name answers 401 alike, and an unknown name still costs a password verification, so that timing does not tell them apart.
24	
25	#### A session lasts TOKEN_TIME and can be refreshed
26	
27	A session token is valid for TOKEN_TIME hours (default 48, at least 1, at most 400 days).
28	It is accepted as bearer header or from the cookie mealie.access_token, which the server sets on sign-in; scripts of the web app can read it.
29	The cookie is Secure over HTTPS, and SameSite=None and partitioned only when the client says over HTTPS that it is embedded.
30	POST /api/auth/refresh exchanges a valid session token for a new one and renews the cookie; without a valid token it answers 401.
31	
32	#### Signing out clears the cookies
33	
34	POST /api/auth/logout clears the session cookie and the ID token cookie.
35	The token itself is not revoked and stays valid until it expires.
36	With OIDC_SIGNOUT_ENABLED, a session that signed in through the OIDC web flow also gets the address that ends the session at the provider; a provider that is unreachable or cannot do that does not stop the sign-out.
37	
38	#### Repeated wrong passwords lock the account
39	
40	Each wrong password for a Mealie account counts; a successful sign-in resets the count.
41	At SECURITY_MAX_LOGIN_ATTEMPTS (default 5) the account is locked and password sign-in answers 423, also with the right password.
42	After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.
43	An administrator can release 
... [11081 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/stories.json <<'EOF'
{
 "accounts/general.md": [
  "As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.",
  "As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts."
 ],
 "accounts/administration/general.md": [
  "As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.",
  "As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident."
 ],
 "accounts/administration/ai-and-first-time-setup.md": [
  "As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.",
  "As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.",
  "As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.",
  "As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.",
  "As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.",
  "As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin."
 ],
 "accounts/administration/backups-and-maintenance.md": [
  "As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.",
  "As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.",
  "As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.",
  "As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.",
  "As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.",
  "As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family."
 ],
 "accounts/administration/managing-users-and-
... [7456 more characters]
````
<details><summary>result, 497 chars</summary>

````
accounts/general.md 2
accounts/administration/general.md 2
accounts/administration/ai-and-first-time-setup.md 6
accounts/administration/backups-and-maintenance.md 6
accounts/administration/managing-users-and-households.md 6
accounts/administration/scheduled-tasks.md 6
accounts/users/general.md 2
accounts/users/accounts-and-profiles.md 6
accounts/users/external-sign-in.md 6
accounts/users/passwords-and-api-tokens.md 6
accounts/users/registration.md 6
accounts/users/sign-in-and-sessions.md 6
60
````
</details>

I wrote 60 user stories to `/work/handoff/stories.json`. There are six for each of the nine subject files and two for each of the three `general.md` files. `git status` shows no changes in the repository.

I read "two more than it has" as two new stories on top of what each `general.md` already has, so the file holds only the new ones. The existing goals aren't repeated. If you meant a total of "existing plus two" counted some other way, the three `general.md` entries are the ones to adjust.
