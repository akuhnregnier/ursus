# Accounts

## Goals

- As a visitor I want to make my own account and keep it current, so that I can use the product without asking anybody.
- As a superuser I want to manage all accounts, so that I control who can use the product.

## Rules

### An account has an email, a password and optionally a full name

No two accounts have the same email.
Email and full name have at most 255 characters.
An account is shown without its password.

### Anybody can create an account

It takes an email, a password of 8 to 128 characters and optionally a full name.
The new account is active and an ordinary user, and can sign in at once, without confirming the email.
An email that already has an account is refused, and the answer says so.

### Users see and change their own account

They can change their full name and email, without confirming a new email.
An email of another account is refused.
They can't change whether they are active or a superuser.
An ordinary user can't see or change other accounts.

### Changing the own password needs the current one

The new password has 8 to 128 characters and differs from the current one.

### An ordinary user can delete their own account

Their [items](items.md) are deleted with it.
A superuser can't delete their own account.

### A superuser can list, create, change and delete accounts

The list shows the number of all accounts, and the accounts in pages, 100 at a time unless asked otherwise.
Accounts that have a creation time are listed newest first among each other.
A new account takes a password of 8 to 128 characters, and is an active ordinary user unless the superuser says otherwise.
A superuser can change email, full name, password, and whether an account is active or a superuser.
An email of another account is refused.
A superuser can delete any account but their own, and its items are deleted with it.

### A new account made by a superuser is announced by email

This happens with [email set up](emails.md).
The password is sent in it as plain text.
