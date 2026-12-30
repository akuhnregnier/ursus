# Accounts

## Rules

### An account is known by its email address

The address has to be a valid email address of at most 255 characters, and no two accounts have the same one.
A name is optional and has at most 255 characters.
Accounts made without signing in in development mode skip the check of the address and of the password length, and need a name.

### An account is active or not, administrator or not

A deactivated account can't sign in, and a sign-in it already has stops working at once.
The same holds for a deleted account.
Apart from the setup, which creates the first administrator, only an administrator deactivates an account or makes it an administrator.

### A new password has 8 to 128 characters

This holds when somebody signs up, changes their own password or sets one with a password link, and when an administrator creates an account.

### Deleting an account deletes its items

Both are gone for good.
