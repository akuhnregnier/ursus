# The product as a whole

## Goals

As a team that starts a new web product, we want accounts, sign-in and a first kind of user data ready to use, so that we can spend our time on what is our own.

## Rules

### Everything about accounts and items needs a sign-in

Only signing in, signing up, asking for a password recovery link, setting a new password with such a link the health check and the web app's own pages are open to anyone.
The description of the interface and its interactive documentation are open too.
An installation for development has one more way to create users without signing in, see the setup rules.

### A deactivated account can't act

It can't sign in, and a sign-in made before the deactivation doesn't work while the account is deactivated.

### Lists come in pages, newest first

A list of users or items gives at most 100 entries, unless the caller asks for another number, and can skip entries from the start.
Entries are ordered by the time they were created, newest first.
Entries from before creation times were recorded have no such time and stand ahead of the others.
Each list also states a total count.

### Deleting an account deletes its items

This holds whether users delete their own account or an administrator does it, and it can't be undone.
