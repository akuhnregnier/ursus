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

## A password change ends sessions but not API tokens

However a password is changed or reset, session tokens issued before the change are refused. API tokens stay valid and are revoked one by one.

Applies to: Signing in, tokens and passwords.

## User account: who someone is and what they may do

An account belongs to one group and one household of that group. Its username and its email address are unique in the installation. It has one sign-in method (Mealie, LDAP, OIDC or reverse proxy); the Mealie password form accepts the password stored in Mealie only for accounts of method Mealie. Its permissions are: administrator, manage household, manage group, invite, organize. An administrator always has all of them.

## Signing in, tokens and passwords

Password sign-in, the session it starts, API tokens, lockout and changing or resetting a password.

### Remember-me keeps the cookie, it does not lengthen the session

Remember-me only decides whether the session cookie outlives the browser session. Every session token lasts TOKEN_TIME either way, and a refresh keeps the choice.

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
