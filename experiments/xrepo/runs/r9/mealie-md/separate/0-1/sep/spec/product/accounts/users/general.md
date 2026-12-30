# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.

### Only the first 72 bytes of a password count

Passwords are hashed with bcrypt after being cut to 72 bytes in UTF-8, both when stored and when checked.
Two passwords that agree in those bytes both sign in.

### Demo mode protects the default account from every route

In demo mode, updates, password changes and deletion aimed at the account with the default email address change nothing, yet are answered as if they had worked.

### A wrong current password counts towards the lock

Every further call that asks a signed-in person for their current password counts a wrong one like a failed sign-in, and answers 423 while the account is locked.
Otherwise an open browser is a place to guess without end.

### Spaces around a username or address don't matter

Every further call that takes a username or e-mail address to find an account strips spaces before and after it and ignores letter case; passwords are taken as typed.
Phone keyboards add a space after a suggested word.

### An API token cannot take over the account

Every further call that changes how somebody gets into an account (password, e-mail address, sign-in method, API tokens) answers 403 to an API token and needs a session.
A token pasted into a script must not be enough to lock its owner out.
