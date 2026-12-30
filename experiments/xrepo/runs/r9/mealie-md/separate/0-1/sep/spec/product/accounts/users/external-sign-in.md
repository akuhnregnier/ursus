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
Where a user or admin group is configured, only members of one of them get in, and the admin group, if set, grants or removes administrator.
An unknown person gets an account in the default group and household unless OIDC_SIGNUP_ENABLED is off.
A refusal answers 401.

#### Native apps sign in through OIDC with their own code exchange

A native client reads the provider settings at /api/auth/oauth/native/config and posts its authorization code and PKCE verifier to /api/auth/oauth/native/token, under the same account rules as the web flow.
Both answer 404 without OIDC, a rejected code 401.
OIDC_NATIVE_CLIENT_ID gives these clients their own client id; only then can OIDC_NATIVE_CONFIDENTIAL=false leave out the secret.

#### The provider's picture becomes the profile picture

At an OIDC sign-in, the picture claim is fetched and stored as the profile picture when its content changed.
Only HTTPS and public addresses are allowed, except for the provider's own host and the HTTP allow list; the disallow list always wins.
At most 5 MB and 3 redirects are followed.
A picture that cannot be used never fails the sign-in.

#### A trusted reverse proxy names the user in a header

With reverse proxy sign-in enabled (else 404), GET /api/auth/reverse-proxy signs in the account whose username or email stands in the configured header, whatever its sign-in method.
When a shared secret is configured, the request must carry it, else 401.
An unknown name answers 401 unless proxy sign-up is on, which creates a non-administrator; a name without @ gets a placeholder address.

### External sign-in edges

#### A failed LDAP check falls through to the Mealie password

With LDAP configured, when the directory does not accept the name and password, the form tries the ordinary Mealie sign-in, which succeeds only for accounts of method Mealie.

#### A directory entry must supply id, name and mail

A first LDAP sign-in is refused with 401 and no account is created when the entry lacks the id, name or mail attribute.
The attributes default to uid, name and mail.

#### Where a new OIDC account gets its username

The username comes from preferred_username, else username, else the user claim.
If the account cannot be created, for instance because the username or email is taken, the sign-in answers 401.

#### Other native exchange failures are server errors

At the native token call only an OAuth error answers 401; an unreachable provider or an ID token that fails validation, such as a wrong nonce, answers 500.

#### How the reverse proxy call is checked

The user name is read from REVERSE_PROXY_AUTH_HEADER (default X-Forwarded-User) and the secret, if set, from REVERSE_PROXY_AUTH_SECRET_HEADER (default X-Mealie-Reverse-Proxy-Secret).
A missing name or secret answers 401, and the session cookie set is always a remembered one.
