# Users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile. Administrators manage the accounts.

## Nobody raises their own rights

No request of a user about their own account gives them a permission or, unless they are an administrator, moves them to another group or household.

## Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response. The secret of an API token is returned once, when it is created.

## At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Applies to: Administration and scheduled tasks.

## Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

## Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie. The token lasts TOKEN_TIME whichever way was used.

Applies to: Password sign-in calls, External sign-in edges, Session tokens and cookies.

## Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address. A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

Applies to: Password sign-in calls, Password change and recovery calls, Registration and first-start calls.

## Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case. Asking for a reset link matches the email address the same way.

Applies to: Password sign-in calls, External sign-in edges, Password change and recovery calls.

## The user routes act only on one's own account

Changing a profile, uploading a picture, and reading or setting ratings and favorites under /api/users/{id} answer 403 for another user's id, also for administrators. Administrators change other accounts through /api/admin/users.

Applies to: Profile and account calls.

## The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422. Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.

Applies to: Password change and recovery calls, Registration and first-start calls, Profile and account calls.

## Only the first 72 bytes of a password count

Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked. Two passwords that agree in those bytes both sign in.

Applies to: Password sign-in calls, Password change and recovery calls, Registration and first-start calls, Profile and account calls.

## Accounts created by external sign-in start without household permissions

An account created at a first LDAP, OIDC or reverse proxy sign-in lands in the default group and household without the invite, manage or organize permissions. Only an LDAP admin filter or an OIDC admin group makes it an administrator, which brings all permissions.

Applies to: External sign-in edges.

## Demo mode protects the default account from every route

In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are answered as if they had worked.

Applies to: Profile and account calls, Password change and recovery calls.

## A wrong current password counts towards the lock

Every further call that asks a signed-in person for their current password counts a wrong one like a failed sign-in, and answers 423 while the account is locked. Otherwise an open browser is a place to guess without end.

## A new way to change one's address asks for the password

Every further call by which somebody changes the e-mail address of their own Mealie-method account needs currentPassword, and answers 400 without the right one. People lost accounts through a tablet left signed in in the kitchen.

## Spaces around a username or address don't matter

Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed. Phone keyboards add a space after a suggested word.

## An API token cannot take over the account

Every further call that changes how somebody gets into an account (password, e-mail address, sign-in method, API tokens) answers 403 to an API token and needs a session. A token pasted into a script must not be enough to lock its owner out.

## An uploaded picture is upright and carries no metadata

Every further way of uploading a picture of a person turns it as its EXIF orientation says and then removes all metadata before storing it. Portraits lay on their side, and phone photos told where the family lives.

## What the provider overwrites cannot be edited

A field that each LDAP or OIDC sign-in takes from the provider is refused with 403 by every further call that would change it for such an account, with a sentence in detail.message saying where to change it. Edits that vanished at the next sign-in looked like a bug.

## A dead invitation says so before the form

Every further way of joining by invitation checks the token before it asks for any personal detail, and answers 400 with a sentence in detail.message if it can't be used. People filled in the whole form only to be turned away at the end.

Applies to: Households.

## A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed. Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Applies to: Administration and scheduled tasks.

## Access uses the rights of the moment

Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made. Somebody who had moved out could otherwise still reach the old household.

Applies to: Households.

## Signing in leads back to where one was going

Whoever is sent to sign in from a page is brought back to that page afterwards, by password and by external provider alike, and only to paths of this installation. A link to a recipe that ended on the start page had to be searched for again.

Applies to: the whole product.

## An expired session loses nothing typed

Every further form that saves keeps what was typed when the save answers 401, and offers it again after the same user has signed in. People lost long texts written while the session ran out.

Applies to: the whole product.

## Secrets don't go into the query string

No further call takes a password or a token in the query string; they go in the body or a header. Query strings end up in proxy logs that people paste when asking for help.

Applies to: the whole product.

## A personal choice follows the person

Every further setting that a signed-in person chooses for themselves is stored on their account, not only in the browser, and applies on their next device. People set everything up again on each phone and tablet.

Applies to: the whole product.

## A password change ends sessions but not API tokens

However a password is changed or reset, session tokens issued before the change are refused. API tokens stay valid and are revoked one by one.

Why: Changing the password is how people evict someone from their account; ending API tokens too would break their integrations at every change.

Applies to: Signing in, tokens and passwords.

## Sessions from before a password change are refused by their issue time

A password change records the moment, to the whole second, and any session token issued earlier, or carrying no issue time, answers 401. A token issued within the same second still works.

Why: Changing the password is how someone evicts an intruder; token issue times are whole seconds, so a finer mark would lock out a token made right after the change.

Applies to: Session tokens and cookies, Password change and recovery calls.

## Reset mail is prepared after the answer

A failure while making the token or sending the reset mail is only written to the log. With SMTP not enabled the token is still created, replacing earlier ones, and nothing is sent.

Why: Response time and status must not reveal whether the address belongs to an account.

Applies to: Password change and recovery calls.

## The server sets the session cookie

Every sign-in and refresh delivers the session cookie itself in a Set-Cookie header, with path / and SameSite=Lax unless the client is embedded, instead of leaving the client to write it.

Why: Safari limits cookies written by scripts to seven days, which cut sessions shorter than TOKEN_TIME.

Applies to: Session tokens and cookies, Password sign-in calls, External sign-in edges.

## A provider picture never stops a sign-in

Whatever goes wrong while fetching, reading or storing the OIDC picture, including a malformed value, a refused address or an undecodable image, the sign-in succeeds and the previous picture stays.

Why: The claim may be edited by the users themselves at some providers.

Applies to: External sign-in edges.

## User account: who someone is and what they may do

An account belongs to one group and one household of that group. Its username and its email address are unique in the installation. It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie. Its permissions are: administrator, manage household, manage group, invite, organize. An administrator always has all of them.

## Signing in, tokens and passwords

Password sign-in, the session it starts, API tokens, lockout and changing or resetting a password.

### Remember-me keeps the cookie, it does not lengthen the session

Remember-me only decides whether the session cookie outlives the browser session. Every session token lasts TOKEN_TIME either way, and a refresh keeps the choice.

Why: When remember-me widened the token lifetime, the checkbox did nothing wherever TOKEN_TIME was already longer.

Applies to: Signing in, tokens and passwords.

### Sign in with username or email and password

Posting credentials to /api/auth/token with a username or an email address, in any letter case, and the right password returns a bearer token with its lifetime in seconds. A wrong password or an unknown name answers 401 alike, and an unknown name still costs a password verification, so that timing does not tell them apart.

Follows: User account: who someone is and what they may do.

### A session lasts TOKEN_TIME and can be refreshed

A session token is valid for TOKEN_TIME hours (default 48, at least 1, at most 400 days). It is accepted as bearer header or from the cookie mealie.access_token, which the server sets on sign-in; scripts of the web app can read it. The cookie is Secure over HTTPS, and SameSite=None and partitioned only when the client says over HTTPS that it is embedded. POST /api/auth/refresh exchanges a valid session token for a new one and renews the cookie; without a valid token it answers 401.

Follows: User account: who someone is and what they may do.

### Signing out clears the cookies

POST /api/auth/logout clears the session cookie and the ID token cookie. The token itself is not revoked and stays valid until it expires. With OIDC_SIGNOUT_ENABLED, a session that signed in through the OIDC web flow also gets the address that ends the session at the provider; a provider that is unreachable or cannot do that does not stop the sign-out.

Follows: User account: who someone is and what they may do.

### Repeated wrong passwords lock the account

Each wrong password for a Mealie account counts; a successful sign-in resets the count. At SECURITY_MAX_LOGIN_ATTEMPTS (default 5) the account is locked and password sign-in answers 423, also with the right password. After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count. An administrator can release expired locks, or with force all locks. A lock only stops password sign-in: existing sessions and API tokens keep working.

Follows: User account: who someone is and what they may do.

### Users create and revoke their own API tokens

A signed-in user creates a named API token at /api/users/api-tokens. It acts as that user, lasts 5 years or until revoked, and its secret is returned only on creation. Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401. An API token cannot be exchanged for a session token (400).

Follows: User account: who someone is and what they may do.

### A user changes their password with the current one

PUT /api/users/password sets a new password of at least 8 characters when the current password is right, otherwise 400. LDAP accounts cannot change their password in Mealie.

Follows: User account: who someone is and what they may do.

### A forgotten password is answered with a reset link by email

Asking at /api/users/forgot-password answers the same whether or not the address belongs to an account, also when sending fails; the token and the mail are made after the response. The account of that address (any letter case) gets a link with a reset token, which replaces its earlier ones. LDAP accounts get none.

Follows: User account: who someone is and what they may do.

### A reset token sets a new password once

A reset token sets a new password at /api/users/reset-password within PASSWORD_RESET_TOKEN_TIME hours (default and minimum 1). Using it removes all reset tokens of the account. An unknown, used or expired token answers 400 and changes nothing.

Follows: User account: who someone is and what they may do.

## New accounts

How an installation gets its first account, and how people register, with or without an invitation.

### An empty installation starts with a default administrator

An installation without users creates the administrator changeme@example.com with the password MyPassword. The app reports a first login as long as an account with that address exists. In demo mode this account cannot be changed or deleted.

Follows: User account: who someone is and what they may do.

### Registering with a new group

POST /api/users/register without an invitation is answered 403 unless ALLOW_SIGNUP is on (default off). It names a new group and may name its household; the two passwords must match, email and username are stored in lower case, and a taken one answers 409. The new user holds the household, group, invite and organize permissions, but is not an administrator. Example foods and units in the chosen language are added on request.

Follows: User account: who someone is and what they may do.

### An invitation lets someone join a household

A user with the invite permission creates an invitation for a number of uses, for their own household; only an administrator may choose another one, and only administrators list invitations. It can be mailed as a registration link. Registering with it works while open sign-up is off, puts the new user into its group and household without any permissions, and uses it once; a used-up or unknown token answers 400. Invitations older than 4 days are removed daily. With ALLOW_PASSWORD_LOGIN off, none can be created or mailed.

Follows: User account: who someone is and what they may do.

## External sign-in

Signing in through a directory, an OIDC provider or a trusted reverse proxy, each only when configured.

### An OIDC sign-in adopts an existing account only by a verified email

OIDC sign-in takes over a matching existing account whatever its sign-in method. It is refused unless the provider marks the email as verified, except where the administrator turned OIDC_REQUIRES_EMAIL_VERIFICATION off.

Why: A provider that lets people assert any address would otherwise let them sign in as somebody else.

Applies to: Signing in through an OIDC provider, Native apps sign in through OIDC with their own code exchange.

### Signing in against an LDAP directory

With LDAP configured, the password form checks unknown names and LDAP accounts against the directory; Mealie accounts keep their own password. The name is taken literally in the search, which must find exactly one entry within the user filter, and an empty password is refused. A first sign-in creates an account in the default group and household from the directory's id, name and mail. With an admin filter set, each sign-in grants or removes administrator accordingly.

Follows: User account: who someone is and what they may do.

### Signing in through an OIDC provider

/api/auth/oauth sends the browser to the provider, with PKCE, and the callback signs in. Name, email and the user claim (default email) are required, taken from the ID token or else from the userinfo endpoint. The user claim is matched against username or email. Where a user or admin group is configured, only members of one of them get in, and the admin group, if set, grants or removes administrator. An unknown person gets an account in the default group and household unless OIDC_SIGNUP_ENABLED is off. A refusal answers 401.

Follows: User account: who someone is and what they may do.

### Native apps sign in through OIDC with their own code exchange

A native client reads the provider settings at /api/auth/oauth/native/config and posts its authorization code and PKCE verifier to /api/auth/oauth/native/token, under the same account rules as the web flow. Both answer 404 without OIDC, a rejected code 401. OIDC_NATIVE_CLIENT_ID gives these clients their own client id; only then can OIDC_NATIVE_CONFIDENTIAL=false leave out the secret.

Follows: User account: who someone is and what they may do.

Builds on: Signing in through an OIDC provider.

### The provider's picture becomes the profile picture

At an OIDC sign-in, the picture claim is fetched and stored as the profile picture when its content changed. Only HTTPS and public addresses are allowed, except for the provider's own host and the HTTP allow list; the disallow list always wins. At most 5 MB and 3 redirects are followed. A picture that cannot be used never fails the sign-in.

Follows: User account: who someone is and what they may do.

Builds on: Signing in through an OIDC provider.

### A trusted reverse proxy names the user in a header

With reverse proxy sign-in enabled (else 404), GET /api/auth/reverse-proxy signs in the account whose username or email stands in the configured header, whatever its sign-in method. When a shared secret is configured, the request must carry it, else 401. An unknown name answers 401 unless proxy sign-up is on, which creates a non-administrator; a name without @ gets a placeholder address.

Follows: User account: who someone is and what they may do.

## Profiles and account management

A user's own profile and picture, and what administrators do with all accounts.

### Users read and edit their own profile

/api/users/self returns the signed-in user with the names of their API tokens. PUT /api/users/{id} changes only one's own account, also for administrators; changing one's permissions, or as a non-administrator one's group or household, answers 403.

Follows: User account: who someone is and what they may do.

### Users have a profile picture

A new account gets one of the default pictures. A user can upload a picture for their own account only; it is stored as WebP. Profile pictures are served at /api/media/users/{id}/profile.webp to anyone, without signing in.

Follows: User account: who someone is and what they may do.

### Administrators manage the accounts of all groups

Only administrators use /api/admin/users. They list, create, change and delete accounts of every group, cannot change their own administrator status, and can obtain a password reset token for an address to hand over themselves (none for unknown or LDAP accounts).

Follows: User account: who someone is and what they may do.

Builds on: A reset token sets a new password once.

### Deleting an account keeps its recipes

When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a household manager, then the oldest account. Its API tokens, reset tokens and picture are removed.

Follows: User account: who someone is and what they may do.

## Password sign-in calls

The details of signing in with a form post: what is read, what is refused and how failed attempts and locks are counted.

### The token call takes form fields

POST /api/auth/token reads username, password and remember_me (default false) as form data. A missing username or password counts as empty and ends in 401, not in a validation error.

### The attempt that locks still answers 401

The wrong password that reaches SECURITY_MAX_LOGIN_ATTEMPTS locks the account but is itself answered 401; 423 starts with the next attempt.

### A lock that has run out still blocks until it is released

After SECURITY_USER_LOCKOUT_TIME has passed, password sign-in keeps answering 423 until the hourly task or an administrator resets the failed count, so the wait can be up to an hour longer.

Builds on: The attempt that locks still answers 401.

### Only Mealie password accounts are counted

Failed password attempts are counted and locked only for accounts of method Mealie. A failed LDAP bind, or a password tried on an OIDC or reverse proxy account, adds nothing to the count.

### Releasing locks by call

POST /api/admin/users/unlock takes force (default false) and answers with the number of accounts released. Without force only locks older than the lockout time are released; 0 is a normal 200 answer.

### Operators can release all locks from the command line

A script on the server asks for a y confirmation and then releases every locked account and resets its failed count, however recent the lock.

### ALLOW_PASSWORD_LOGIN does not close the token call

The setting is reported to clients and stops invitations, but POST /api/auth/token still signs in accounts with a correct password when it is off.

## Session tokens and cookies

How a session token is checked, carried, renewed and ended on the server.

### The bearer header wins over the cookie

A request is authenticated by the Authorization bearer token, and by the cookie mealie.access_token only when no bearer token is sent. An invalid header token is not rescued by a valid cookie and answers 401.

### When a token is refused

A token with a bad signature, past its expiry, without a user, or for an account that no longer exists answers 401 "Could not validate credentials" with a Bearer challenge. A signed-in user who is not an administrator gets 403 on administrator routes.

### Refreshing does not end the old token

A refresh issues a token with a full new TOKEN_TIME, and the token it replaced stays valid until its own expiry. There is no limit on how often a session can be refreshed.

### Embedding is announced by a request header

A client says it is embedded with X-Mealie-Embedded: true; the header has no effect on a plain HTTP request. Sign-out clears the cookie with the same attributes, so an embedded client has to send it there too.

### The provider's ID token is kept in its own cookie

With OIDC_SIGNOUT_ENABLED, the web callback stores the ID token in an HttpOnly cookie sent only to /api/auth, with the same lifetime as the session cookie, and a refresh renews it. The native sign-in does not set it.

### What sign-out answers

POST /api/auth/logout needs a valid session and answers with a message in the language of Accept-Language and redirect_url, which is empty unless the provider session is to be ended. After signing out at the provider the browser is sent back to Mealie's login page.

## API token calls

Creating, listing, using and deleting long-lived API tokens.

### Creating an API token

POST /api/users/api-tokens takes a name and an optional integrationId (default generic) and answers 201 with id, name, creation time and the secret. Names need not be unique and have no length limit, and the number of tokens per user is not limited.

### API tokens are listed with the own profile

Besides the name, each token listed in the own profile carries its id and creation time, which is what a caller needs to delete it. Expired tokens are not removed automatically.

### Deleting an API token

DELETE /api/users/api-tokens/{id} answers with the deleted token's name. An unknown id answers 404, and being an administrator does not allow deleting another user's token.

### An API token has its owner's current rights

Each request with an API token is checked against the stored token and then acts with the owner's present group, household and permissions, so the token keeps working after the owner is moved.

### An API token can manage API tokens

A request signed with an API token is treated as its owner, so it can create further tokens and delete existing ones.

## Password change and recovery calls

Changing a password, asking for a reset link, redeeming it and the command line tools for operators.

### Changing the password

PUT /api/users/password takes currentPassword and newPassword. A wrong current password answers 400 with a message in the caller's language; an LDAP account gets 400 before the password is looked at.

### A password change also ends the caller's own session

The call that changes the password returns no new token, so the session that made it is refused afterwards like every other one.

Builds on: Sessions from before a password change are refused by their issue time.

### What the reset link looks like

The mail links to BASE_URL/reset-password/?token=… and is written in the language of the request's Accept-Language header. It goes to the address as it was typed in the request.

### What the reset call checks

POST /api/users/reset-password requires token, email, password and passwordConfirm, but only the token and password are used: the email is not compared with the account and the two passwords are not compared by the server.

### A reset does not release a lock

Setting a new password with a reset token or with PUT /api/users/password leaves the failed count and the lock as they are, so a locked account still answers 423.

### Old reset tokens are purged daily

A daily task deletes reset tokens older than PASSWORD_RESET_TOKEN_TIME. An expired token is already refused before the task removes it.

### The administrator's reset token call

POST /api/admin/users/password-reset-token takes an email and answers 201 with the token, without sending mail. It replaces the account's earlier reset tokens, and for an unknown address or an LDAP account it answers 500.

### Operators can set a password from the command line

A script on the server finds an account by email, asks for the new password twice and sets it, which ends the account's sessions. For an externally authenticated account it offers to switch the account back to Mealie sign-in.

## Registration and first-start calls

Registering through the API, what it creates, and what a fresh installation reports.

### How registration fields are read

Email and username are trimmed and lower-cased and the full name is trimmed. The body needs a group name or an invitation token and matching passwords, an unknown locale (default en-US) is refused, and these failures answer 422.

### An empty invitation token is refused as disabled sign-up

A registration that sends groupToken as an empty string answers 403 User Registration is Disabled, even when ALLOW_SIGNUP is on.

### A taken group name is numbered

Registering with the name of an existing group never joins it: a new group is created with (1), (2) and so on appended.

### Naming a household can leave the group with two

A new group always gets a household with the DEFAULT_HOUSEHOLD name. If the registration names a different household, a second one is created and the new user is put into that one.

### The registration switches set preferences

private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.

Builds on: Naming a household can leave the group with two.

### A registration raises a user sign-up event

A successful registration dispatches a user_signup event in the new user's group and household, carrying the username and email address. The answer is 201 with the account and no session, so the user signs in separately.

### How an invitation is used up

Each successful registration with an invitation lowers its remaining uses by one, and the last use deletes it. A group or household name sent along is ignored, and a registration refused for a taken username or email uses nothing.

## External sign-in edges

Edge cases of LDAP, OIDC and reverse proxy sign-in.

### A failed LDAP check falls through to the Mealie password

With LDAP configured, when the directory does not accept the name and password, the form tries the ordinary Mealie sign-in, which succeeds only for accounts of method Mealie.

### A directory entry must supply id, name and mail

A first LDAP sign-in is refused with 401 and no account is created when the entry lacks the id, name or mail attribute. The attributes default to uid, name and mail.

### Where a new OIDC account gets its username

The username comes from preferred_username, else username, else the user claim. If the account cannot be created, for instance because the username or email is taken, the sign-in answers 401.

### Other native exchange failures are server errors

At the native token call only an OAuth error answers 401; an unreachable provider or an ID token that fails validation, such as a wrong nonce, answers 500.

### How the reverse proxy call is checked

The user name is read from REVERSE_PROXY_AUTH_HEADER (default X-Forwarded-User) and the secret, if set, from REVERSE_PROXY_AUTH_SECRET_HEADER (default X-Mealie-Reverse-Proxy-Secret). A missing name or secret answers 401, and the session cookie set is always a remembered one.

## Profile and account calls

Reading, replacing, creating and deleting accounts, and their pictures.

### A profile update replaces the whole profile

PUT /api/users/{id} requires email, and omitted fields fall back to defaults, among them advanced off, announcements shown and sign-in method Mealie. A non-administrator who omits a permission, group or household they have is refused with 403.

### Users can change their own sign-in method

The profile update stores the sign-in method sent, so a user can move their own account for instance from OIDC to Mealie; it is not treated as a permission.

### A taken name in a profile update

Changing one's username or email to one already stored answers 400 Failed to update user, not the 409 that creating an account gives. The email is lower-cased; the username is kept as typed.

### Creating an account as administrator

POST /api/admin/users answers 201, or 409 for a username or email that is taken. The username keeps its letter case, the group and household are given by name, and no mail is sent.

### Administrators are not stopped from deleting themselves

The delete call for accounts has no check against the caller's own id or against removing the last administrator.

### Uploading a profile picture

POST /api/users/{id}/image takes a multipart file field profile, ignores its file name and converts the image to WebP. It changes the account's cache key so that clients fetch the new picture.

## Login page

The web app's login page offers password sign-in, external sign-in and the ways to registration and password reset, according to what the installation allows.

### Where a sign-in leads

After signing in, an administrator of a non-demo installation that still reports a first login goes to the setup wizard. Otherwise a pending redirect target wins, then the person's default activity (recipes of their group unless changed).

Applies to: Login page, Staying signed in and signing out.

### Without password login, password controls are gone

While the installation does not allow password login, the web app leaves out the password form, registration and reset-password links, the profile's password change and the invite buttons.

Applies to: Login page, Profile pages, Invitation dialog, User management pages.

### Redirect targets stay inside the app

The web app follows a redirect target after sign-in only if it starts with a single slash; addresses starting with two slashes or backslashes, and absolute addresses, are ignored.

Why: A crafted login link must not send a person to another site.

Applies to: Login page, Staying signed in and signing out.

### direct=1 asks for the form itself

With direct=1 in the login page's address, the app starts neither the automatic redirect to the OIDC provider nor the reverse proxy sign-in, and shows the form.

Why: Without a way around it, a person who just signed out or whose external sign-in failed would be sent straight back into it.

Applies to: Login page, Staying signed in and signing out.

### Password form only with password login

The email-or-username and password fields, the remember-me box, the Login button and the reset-password link appear only while password login is allowed. The password can be shown or hidden with an icon in the field.

### Remember-me is ticked by default

The remember-me box on the login page starts ticked every time the page is opened.

### Empty login fields are not sent

Pressing Login with an empty name or password shows "please enter your email and password" as an error and sends nothing.

### Messages for a failed sign-in

A refused sign-in shows "Invalid Credentials" for a 401, "Account Locked. Please try again later" for a 423, and a general something-went-wrong message for anything else.

### External sign-in button

With OIDC enabled the login page has a button naming the provider, set off by an "or" divider when the password form is shown too. While an OIDC sign-in is being completed, the password Login button is disabled.

### Automatic redirect to the provider

With OIDC and automatic redirect configured, opening the login page sends the browser straight to the provider, except on the return from the provider.

### A failed OIDC return stays on the form

When completing an OIDC sign-in fails, the login page reopens with direct=1, so it does not redirect to the provider again, and shows the matching error.

### Reverse proxy sign-in happens on its own

With reverse proxy sign-in enabled, the login page shows only a spinner and signs in without input. If the proxy gives no valid identity, the normal form appears; If the request gets no response at all, the page first reloads once as a whole so that the proxy can show its own login.

### Register or Invite Only

The login page shows a Register button when both sign-up and password login are allowed, and otherwise a disabled button reading "Invite Only".

### First-time hint with default credentials

While the installation reports a first login, the login page shows the default email and password with copy buttons and fills both into the form.

### The redirect target survives OIDC

A redirect target given to the login page is kept for the browser tab while the person is away at the OIDC provider, and followed after they return.

Builds on: Redirect targets stay inside the app.

## Staying signed in and signing out

How the web app keeps a session alive, what it does when the session ends and how a person leaves it.

### Signed-out visitors are sent to login and back

Opening a page of this area that needs an account, such as the profile pages or the member list, while signed out leads to the login page, and after signing in to the page that was asked for.

Applies to: Profile pages, User management pages.

### Signing out always works in the browser

Signing out removes the session and everything the app had cached of the person's data even when the server call fails.

Why: The next person at the same browser must not see the previous person's data.

Applies to: Staying signed in and signing out, Profile pages.

### The session is renewed in the background

While the app is open it renews the session after about 60 percent of the token's remaining life, at the earliest after 30 seconds. It recalculates this when the window gets focus, becomes visible or comes back online.

### Failed renewals are retried

A background renewal that fails for another reason than 401, such as being offline, is tried again after 1, 2, 3, 4 and 5 minutes and then left until the person returns to the window or the connection comes back.

Builds on: The session is renewed in the background.

### An expired token does not interrupt a request

A request answered 401 is repeated once after renewing the session. If renewing fails or the repeat is again 401, the app drops the session and reloads at the login page, remembering the current page as redirect target.

Builds on: Redirect targets stay inside the app.

### Signing out reaches other tabs

When the session cookie is removed in one tab, other open tabs of the app also treat the person as signed out, and a renewed token is taken over by them.

### Logout in the header

The header shows Logout to signed-in people and Login to others. Logout leads to the login page with direct=1, so automatic external or proxy sign-in does not sign the person straight back in; where the identity provider's session is ended too, the browser goes to the provider instead.

## Registration pages

A step-by-step form in the web app for joining a household with an invitation or creating a new group, and the first-time setup of a new installation.

### New passwords are typed twice

Wherever a person chooses their own password in the web app (registration, setup, reset, profile), it is typed a second time, and a mismatch is reported as "passwords must match".

Applies to: Registration pages, Forgot and reset password pages, Profile pages.

### Password strength is advice only

Registration, setup and the profile's password change rate the password as weak, good, strong or very strong. Passwords under 6 characters or containing password, mealie, admin, qwerty or login score zero; the rating never blocks saving.

Applies to: Registration pages, Profile pages.

### Server messages are shown as they are

When the server refuses an action with a message of its own, the web app shows that message as an error, so registration, profile and account pages need no text of their own for it.

Applies to: Registration pages, Forgot and reset password pages, Profile pages, User management pages, Invitation dialog.

### Giving the invitation token

A token in the page's address leads directly to the account details. Without one, joining asks for the token and Next stays disabled while it is blank. The token is not checked against the server before the registration is submitted.

### Group step

Creating a group asks for a group name, which may not be blank or taken ("group name is taken"), and offers to keep recipes private and to add example data, both unticked. Choosing to create a group drops any invitation token.

### Account step

The account details are username, full name, email, password, password confirmation and an unticked option for advanced content. Next stays disabled until all required fields are valid.

### Taken names are reported while typing

On leaving the username or email field of the registration form, the app asks the server and shows "Username is taken" or "Email is taken" at the field.

### Summary before sending

A last step lists what was entered, without the password, and for a new group also its name, the example data and the privacy choice. The new account takes the language the app is shown in.

### After registering

Success empties the form, says that registration worked and leads to the login page; the person is not signed in automatically. A refusal shows the server's message, or a general one if it sent none, and keeps the entries.

### Setup wizard for administrators

The setup wizard is for administrators only; others are sent to the start page. Its first step also offers to restore a backup or to go to the home page instead.

### What the setup wizard asks

The wizard asks for the administrator's own account details and password, whether to allow public access (off) and add example data (on), and optionally AI providers, then shows a summary. Nothing of the account and site settings is saved before Submit.

### What submitting the setup does

Submit replaces the default password, signs in again with the new one, updates the account, sets the privacy of the first group and household and adds foods and units in the shown language if chosen. A failed part shows a general error, and the wizard still moves to its final page.

Builds on: What the setup wizard asks.

## Forgot and reset password pages

The two pages of the web app for asking for a reset link and setting a new password with it.

### Asking for a reset link

The forgot-password page takes an email address, which must look like one. On success it says "Email Sent" and returns to the login page; otherwise it says "Error Sending Email" and stays.

### Setting the new password

The reset page asks for the email, the new password and its confirmation; opened without a token in the address, its button is disabled and reads "Token Required". Success says "Password updated" and leads to the login page.

### A dead reset link offers a new one

When the server answers 400, the reset page says the link expired or is not valid and shows a button to the forgot-password page. Other failures show a general error without it.

## Profile pages

The web app's pages where a signed-in person sees their account, edits it, and manages password, picture, preferences and API tokens.

### Links a person may not use are left out

The profile page leaves out what needs a permission the person lacks: household settings, webhooks and notifiers need manage household; members and group settings need manage; data management needs organize; the invite button needs invite.

Applies to: Profile pages, Invitation dialog, User management pages.

### Advanced features are hidden unless switched on

Links to API tokens, webhooks, notifiers and data migrations appear only for accounts with advanced features on, and opening the API token page without it leads to the start page.

Applies to: Profile pages.

### Profile overview

The profile page greets the person by full name and shows the household's numbers of recipes, categories, tags and tools as cards that link to those lists. The number of users is shown only to people who may manage the group.

### Editing name and email

The settings page changes username, full name and email with an Update button. A missing or malformed email is not saved.

### Checkboxes save at once

Ticking or unticking "show announcements" or advanced features on the settings page saves the account immediately, without Update.

### Default activity is per browser

The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in. The choice is stored in this browser, not with the account.

### Uploading a picture

The settings page shows the current picture with an upload button that accepts image files and sends the chosen file at once, without a preview or cropping step.

### Changing the password

A Change Password button swaps the details for the password form, and is absent while password login is not allowed. Update is disabled until the two new passwords are equal and not empty, and after a successful change the app signs out to the login page.

### Creating an API token in the web app

The API token page counts the active tokens and has a name field; Generate is disabled while it is empty. The new secret is shown with a copy button and a warning that it cannot be viewed again, until Close is pressed.

### Listing and deleting API tokens

Active tokens are listed with name and creation date, each with a delete button that revokes it at once without asking for confirmation.

## Invitation dialog

A dialog of the web app that makes a registration link and can mail it.

### Where invitations are made

A person with the invite permission opens the dialog from their profile, and administrators also from the user management page. Both buttons are absent while password login is not allowed.

### A single-use link

The dialog shows a registration link good for one use, with a copy button. For non-administrators it is created as soon as the dialog opens, so each opening makes a new one. An administrator first picks a group and one of its households, and the link is created once the household is chosen.

### Mailing the link

The Invite button stays disabled until the address field holds a valid email; Enter in the field also sends. The app says "Email Sent" or "Error Sending Email" and closes the dialog either way.

## User management pages

The web app's pages where administrators manage all accounts and household managers set members' permissions.

### Administrator ticks every permission

In the administrator's create and edit forms, ticking administrator ticks and locks all permissions and advanced features, and unticking it clears them all.

Applies to: User management pages.

### All accounts in one table

The user management page lists every account on one unpaged table with id, username, full name, email, group, household, sign-in method and an administrator mark. A click on a row opens that account.

### Deleting asks for confirmation

Deleting an account from the table asks for confirmation, with an extra warning when the administrator is about to delete their own account.

### Unlocking all locked accounts

The action "Reset Locked Users" releases all locks, including those not yet expired, and reports how many users were unlocked.

### Creating an account

The create form needs a group before a household can be chosen, a username, full name, email and a password of at least 8 characters. The sign-in method cannot be chosen, the account gets Mealie; success returns to the list.

### Fixed fields when editing

When editing an account the group cannot be changed, while the household can be changed within it. The administrator box is disabled for accounts that don't use the Mealie sign-in method; an unknown account shows "user not found".

### Handing out a reset link

The edit page can generate a password reset link, shown with a copy button and, when the account has an email, a button that mails a reset link to that address.

### Member permissions table

The household's member page lists members with picture, username, full name and role, and checkboxes for manage, organize, invite and manage household. A change is saved at once; one's own row and administrators' rows are disabled.
