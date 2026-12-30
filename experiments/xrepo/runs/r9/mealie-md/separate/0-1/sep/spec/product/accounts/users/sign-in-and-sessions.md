# Sign-in and sessions

## Rules

### What the session cookie carries

Every sign-in and refresh delivers the session cookie with path / and SameSite=Lax unless the client is embedded.

### Signing in, tokens and passwords

Password sign-in, the session it starts, API tokens, lockout and changing or resetting a password.

#### Remember-me keeps the cookie, it does not lengthen the session

Remember-me only decides whether the session cookie outlives the browser session.
Every session token lasts TOKEN_TIME either way, and a refresh keeps the choice.

Why: When remember-me widened the token lifetime, the checkbox did nothing wherever TOKEN_TIME was already longer.

#### Sign in with username or email and password

Posting credentials to /api/auth/token with a username or an email address, in any letter case, and the right password returns a bearer token with its lifetime in seconds.
A wrong password or an unknown name answers 401 alike, and an unknown name still costs a password verification, so that timing does not tell them apart.

#### A session lasts TOKEN_TIME and can be refreshed

A session token is valid for TOKEN_TIME hours (default 48, at least 1, at most 400 days).
It is accepted as bearer header or from the cookie mealie.access_token, which the server sets on sign-in; scripts of the web app can read it.
The cookie is Secure over HTTPS, and SameSite=None and partitioned only when the client says over HTTPS that it is embedded.
POST /api/auth/refresh exchanges a valid session token for a new one and renews the cookie; without a valid token it answers 401.

#### Signing out clears the cookies

POST /api/auth/logout clears the session cookie and the ID token cookie.
The token itself is not revoked and stays valid until it expires.
With OIDC_SIGNOUT_ENABLED, a session that signed in through the OIDC web flow also gets the address that ends the session at the provider; a provider that is unreachable or cannot do that does not stop the sign-out.

#### Repeated wrong passwords lock the account

Each wrong password for a Mealie account counts; a successful sign-in resets the count.
At SECURITY_MAX_LOGIN_ATTEMPTS (default 5) the account is locked and password sign-in answers 423, also with the right password.
After SECURITY_USER_LOCKOUT_TIME hours (default 24) the hourly task releases it and resets the count.
An administrator can release expired locks, or with force all locks.
A lock only stops password sign-in: existing sessions and API tokens keep working.

#### Users create and revoke their own API tokens

A signed-in user creates a named API token at /api/users/api-tokens.
It acts as that user, lasts 5 years or until revoked, and its secret is returned only on creation.
Only its owner can revoke it (another user of the group gets 403); a revoked token answers 401.
An API token cannot be exchanged for a session token (400).

#### A user changes their password with the current one

PUT /api/users/password sets a new password of at least 8 characters when the current password is right, otherwise 400.
LDAP accounts cannot change their password in Mealie.

#### A forgotten password is answered with a reset link by email

Asking at /api/users/forgot-password answers the same whether or not the address belongs to an account, also when sending fails; the token and the mail are made after the response.
The account of that address (any letter case) gets a link with a reset token, which replaces its earlier ones.
LDAP accounts get none.

#### A reset token sets a new password once

A reset token sets a new password at /api/users/reset-password within PASSWORD_RESET_TOKEN_TIME hours (default and minimum 1).
Using it removes all reset tokens of the account.
An unknown, used or expired token answers 400 and changes nothing.

### Password sign-in calls

The details of signing in with a form post: what is read, what is refused and how failed attempts and locks are counted.

#### The token call takes form fields

POST /api/auth/token reads username, password and remember_me (default false) as form data.
A missing username or password counts as empty and ends in 401, not in a validation error.

#### The attempt that locks still answers 401

The wrong password that reaches SECURITY_MAX_LOGIN_ATTEMPTS locks the account but is itself answered 401; 423 starts with the next attempt.

#### A lock that has run out still blocks until it is released

After SECURITY_USER_LOCKOUT_TIME has passed, password sign-in keeps answering 423 until the hourly task or an administrator resets the failed count, so the wait can be up to an hour longer.

#### Only Mealie password accounts are counted

Failed password attempts are counted and locked only for accounts of method Mealie.
A failed LDAP bind, or a password tried on an OIDC or reverse proxy account, adds nothing to the count.

#### Releasing locks by call

POST /api/admin/users/unlock takes force (default false) and answers with the number of accounts released.
Without force only locks older than the lockout time are released; 0 is a normal 200 answer.

#### Operators can release all locks from the command line

A script on the server asks for a y confirmation and then releases every locked account and resets its failed count, however recent the lock.

#### ALLOW_PASSWORD_LOGIN does not close the token call

The setting is reported to clients and stops invitations, but POST /api/auth/token still signs in accounts with a correct password when it is off.

### Session tokens and cookies

How a session token is checked, carried, renewed and ended on the server.

#### The bearer header wins over the cookie

A request is authenticated by the Authorization bearer token, and by the cookie mealie.access_token only when no bearer token is sent.
An invalid header token is not rescued by a valid cookie and answers 401.

#### When a token is refused

A token with a bad signature, past its expiry, without a user, or for an account that no longer exists answers 401 "Could not validate credentials" with a Bearer challenge.
A signed-in user who is not an administrator gets 403 on administrator routes.

#### Refreshing does not end the old token

A refresh issues a token with a full new TOKEN_TIME, and the token it replaced stays valid until its own expiry.
There is no limit on how often a session can be refreshed.

#### Embedding is announced by a request header

A client says it is embedded with X-Mealie-Embedded: true; the header has no effect on a plain HTTP request.
Sign-out clears the cookie with the same attributes, so an embedded client has to send it there too.

#### The provider's ID token is kept in its own cookie

With OIDC_SIGNOUT_ENABLED, the web callback stores the ID token in an HttpOnly cookie sent only to /api/auth, with the same lifetime as the session cookie, and a refresh renews it.
The native sign-in does not set it.

#### What sign-out answers

POST /api/auth/logout needs a valid session and answers with a message in the language of Accept-Language and redirect_url, which is empty unless the provider session is to be ended.
After signing out at the provider the browser is sent back to Mealie's login page.

### Login page

The web app's login page offers password sign-in, external sign-in and the ways to registration and password reset, according to what the installation allows.

#### Where a sign-in leads

After signing in, an administrator of a non-demo installation that still reports a first login goes to the setup wizard.
Otherwise a pending redirect target wins, then the person's default activity (recipes of their group unless changed).

#### Without password login, password controls are gone

While the installation does not allow password login, the web app leaves out the password form, registration and reset-password links, the profile's password change and the invite buttons.

#### Redirect targets stay inside the app

The web app follows a redirect target after sign-in only if it starts with a single slash; addresses starting with two slashes or backslashes, and absolute addresses, are ignored.

Why: A crafted login link must not send a person to another site.

#### direct=1 asks for the form itself

With direct=1 in the login page's address, the app starts neither the automatic redirect to the OIDC provider nor the reverse proxy sign-in, and shows the form.

Why: Without a way around it, a person who just signed out or whose external sign-in failed would be sent straight back into it.

#### Password form only with password login

The email-or-username and password fields, the remember-me box, the Login button and the reset-password link appear only while password login is allowed.
The password can be shown or hidden with an icon in the field.

#### Remember-me is ticked by default

The remember-me box on the login page starts ticked every time the page is opened.

#### Empty login fields are not sent

Pressing Login with an empty name or password shows "please enter your email and password" as an error and sends nothing.

#### Messages for a failed sign-in

A refused sign-in shows "Invalid Credentials" for a 401, "Account Locked.
Please try again later" for a 423, and a general something-went-wrong message for anything else.

#### External sign-in button

With OIDC enabled the login page has a button naming the provider, set off by an "or" divider when the password form is shown too.
While an OIDC sign-in is being completed, the password Login button is disabled.

#### Automatic redirect to the provider

With OIDC and automatic redirect configured, opening the login page sends the browser straight to the provider, except on the return from the provider.

#### A failed OIDC return stays on the form

When completing an OIDC sign-in fails, the login page reopens with direct=1, so it does not redirect to the provider again, and shows the matching error.

#### Reverse proxy sign-in happens on its own

With reverse proxy sign-in enabled, the login page shows only a spinner and signs in without input.
If the proxy gives no valid identity, the normal form appears; If the request gets no response at all, the page first reloads once as a whole so that the proxy can show its own login.

#### Register or Invite Only

The login page shows a Register button when both sign-up and password login are allowed, and otherwise a disabled button reading "Invite Only".

#### First-time hint with default credentials

While the installation reports a first login, the login page shows the default email and password with copy buttons and fills both into the form.

#### The redirect target survives OIDC

A redirect target given to the login page is kept for the browser tab while the person is away at the OIDC provider, and followed after they return.

### Staying signed in and signing out

How the web app keeps a session alive, what it does when the session ends and how a person leaves it.

#### Signed-out visitors are sent to login and back

Opening a page of this area that needs an account, such as the profile pages or the member list, while signed out leads to the login page, and after signing in to the page that was asked for.

#### Signing out always works in the browser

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
