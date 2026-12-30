# Administering accounts

## Goals

### Run the user base

As an administrator I want to create, change, deactivate and remove accounts, so that I decide who uses the application.

## Rules

### Only administrators manage other people's accounts

Other users can read their own account by its identifier.
For any other identifier they are refused, whether or not an account has it.

### Administrators see all accounts

The list also says how many there are.
No account that the server returns holds a password or anything made from it.

### Administrators create accounts

They choose the address, the password, the name, and whether the account is active and an administrator.
With email set up, the new user is sent their address and password.

### Administrators change any account

They can change the address, the name, the password, and whether it is active and an administrator.
They need not know the old password, and the user is not told.
An address that another account has is refused.

### Administrators delete accounts, but not their own

Deleting an account also deletes its items.
