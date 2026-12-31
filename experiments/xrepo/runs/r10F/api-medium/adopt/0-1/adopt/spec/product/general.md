# The product

## Goals

As somebody who starts a new product I want accounts, administration and a first kind of record to be there already, so that I can build what is special about my product.

## Rules

### Programs reach the server under /api/v1

The web app and other programs use the same interface.
Signing in there follows the usual OAuth2 form with a user name, which is the email address, and a password.

### A deactivated account can do nothing that needs a sign-in

It can't sign in, and sign-ins it already has stop working at once.
It can't set a new password through a recovery link.

### A newly chosen password has 8 to 128 characters

This holds when somebody signs up, when an administrator creates an account, when users change their own password and when a password is set through a recovery link.

### Names, addresses and titles have at most 255 characters

This holds for email addresses, people's names, item titles and item descriptions.

### No two accounts have exactly the same email address

Creating an account or changing an address is refused when another account already has that address.

### Lists show newer entries first, 100 at a time

This holds for the list of items and the list of accounts.
Among entries whose time of creation is known, newer ones come before older ones.
Whoever asks can skip entries and ask for another number of them.
