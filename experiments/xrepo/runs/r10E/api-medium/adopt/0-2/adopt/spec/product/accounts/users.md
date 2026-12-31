# Accounts and their administration

## Goals

As a newcomer I want to create my own account, so that I can start without asking anybody.

As an administrator I want to manage the accounts, so that I decide who can use the product.

## Rules

### Anyone can sign up

Signing up takes an email address and a password of 8 to 128 characters, and optionally a name.
It always creates an active account without administrator rights.
The address is not verified.

### An email address belongs to one account

Signing up, creating a user or changing an address to one that another account has is refused with a message that says so.
The extra way of creating users in development installations skips this check.
An address and a name have at most 255 characters.

### Users see and change their own account

They can change their name and email address, without giving their password or confirming the new address.
They can't change their own rights or active state this way.

### Users can delete their own account

Administrators can't delete their own account.

### Only administrators see and manage other accounts

They can list and open accounts, create them, change them and delete them, also those of other administrators.
They decide who is an administrator and who is active.
A regular user who asks for another account is refused, whether or not it exists.

### A new account made by an administrator is announced by email

Where sending email is set up, the new user is sent an email with their address, their password and a link to the web app.
The password given at creation has 8 to 128 characters.
