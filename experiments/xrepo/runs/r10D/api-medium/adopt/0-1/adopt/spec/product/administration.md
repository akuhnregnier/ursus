# Account administration

## Goals

As an admin I want to manage who has an account and what they may do, so that only the right people use the product.

## Rules

### Admins create accounts

An admin sets the address, password and name, and whether the account is active and an admin.
An address that already has an account is refused.

### A new user gets their password by email

When email is set up, an account created by an admin is sent an email with its address, its password and a link to the app.

### Admins change any account

An admin can change address, name, password, admin right and whether the account is active.
An address that belongs to another account is refused.

### Deactivating blocks an account without deleting it

It can't sign in, and sign-ins it already has are refused.
When it is activated again, those that haven't expired work again.

### Admins delete other accounts

The account's items are deleted with it, for good.
Other admins can be deleted too.
An admin can't delete themselves.
