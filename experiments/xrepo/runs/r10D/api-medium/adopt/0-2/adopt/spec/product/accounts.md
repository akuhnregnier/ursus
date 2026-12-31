# Accounts

## Goals

- As a visitor I want to create my own account, so that I can use the product without waiting for anybody.
- As an admin I want to manage who has an account and what they may do, so that only the right people have access.

## Rules

### Anyone can create an account

No invitation or approval is needed.
The account is active at once, is not an admin, and its email address is not confirmed.

### An address can't be taken twice

Signing up, creating an account as an admin, or changing an address is refused if another account has exactly that address.
The refusal says that the address is in use.

### Users manage their own account

A signed-in user can see their account and change its name and email address.
A new address is not confirmed.

### Users can delete their own account

A user who is not an admin can delete their account.

### Deleting an account removes its items

The items are removed for good together with the account.

### Only admins see and manage other accounts

Only an admin can list accounts, and view, change or delete another account.
Only an admin can deactivate an account or make it an admin.

### Admins can't delete themselves

An admin can't delete their own account.

### New users are told about their account

When an admin creates an account and email is set up, the new user is sent an email with their sign-in details and a link to the web app.

### Deactivated accounts are shut out

A deactivated account can't sign in, use an earlier sign-in, or reset its password.
