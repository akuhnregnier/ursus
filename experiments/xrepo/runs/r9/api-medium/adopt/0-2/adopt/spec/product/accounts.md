# Accounts

## Goals

As a visitor I want to make my own account, so that I can use the product without waiting for anyone.

As an administrator I want to manage everybody's accounts, so that I decide who can use the product.

## Rules

### Anyone can sign up

Signing up needs an email address and a password; a name is optional.
The new account is an active, ordinary user at once, without confirming the address.
Sign-up can't make an administrator.

### An email address belongs to one account only

Signing up, creating an account or changing an address to one that another account has is refused.

### Names and addresses have at most 255 characters

The address has to have the form of an email address.

### Users see and change their own account

They can read it, change their name and email address, and change their password.
A new address counts at once, without confirming it.
They can't change whether their account is active or an administrator.

### Users can delete their own account

The account and all its items are removed for good.
An administrator can't delete their own account.

### Administrators manage all accounts

They can list, read, create, change and delete accounts.
They can set another account's password, make it an administrator and deactivate it.
Deleting an account removes its items too.

### A user can't look at other accounts

Asking for another account is refused in the same way whether it exists or not.

### Account details never include the password

What the server tells about an account holds neither the password nor its stored form.
