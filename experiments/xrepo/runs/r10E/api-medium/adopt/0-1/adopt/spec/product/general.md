# The server as a whole

## Goals

A team that starts a new web product wants accounts and a first kind of user data ready, so that it can build its own features on them.

## Rules

### Everything needs a sign-in, with few exceptions

A request is refused unless it comes with the valid sign-in of an account that exists and is active.
The exceptions are signing up, signing in, asking for and using a password reset link, the health check, the API description, the web app's own pages and files, and account creation in development mode.

### There are two kinds of account

An account is either an ordinary user or an administrator.
Administrators can manage all accounts, and can change and delete the items of everybody.

### Passwords have 8 to 128 characters when chosen by their owner

This holds at sign-up, at a reset through a link, when somebody changes their password by giving the current one, and when an administrator creates an account.

### Lists show the newest first, a part at a time

Lists of accounts and of items put the newest first, among the entries whose creation time is recorded.
A request says how many entries to skip and how many to return, and gets 100 if it doesn't say how many.
