# Accounts

## Goals

As a person, I want to open an account myself and keep it up to date, so that I can use the product without asking anyone.

As a superuser, I want to manage who has an account and what they may do, so that I stay in control of the product.

## Rules

### Anyone can create an account

It needs an email address and a password, and may have a name.
The address is not confirmed.
The new account is active and is not a superuser.

### An email address belongs to one account

Creating a second account with it is refused, and so is changing another account to it.

### Passwords have 8 to 128 characters

This holds when somebody creates their own account, when a superuser creates one, and when a password is changed by its owner or reset.

### Email addresses and names have at most 255 characters

### Regular users manage only their own account

They can see it, change its name and email address, change its password and delete it.
They can't make themselves a superuser or change whether the account is active.
A change of name or email address needs neither the password nor a confirmation.
Asking for another account is refused, whether it exists or not.

### Changing one's own password needs the current one

The new password has to differ from it.

### Superusers manage all accounts

They can list, see, create, change and delete accounts, set a new password, and decide whether an account is active or a superuser.

### Superusers can't delete their own account

### Deleting an account deletes its items

Both are removed for good.

### A superuser's new account is announced by email

When email is set up and a superuser creates an account, its address gets a welcome message with the email address, the password in readable form and a link to the web app.

### The list of accounts is shown newest first

Among accounts whose time of creation is recorded, the newest comes first.
The list gives 100 accounts unless another number is asked for, can start further down, and tells how many accounts there are in all.
