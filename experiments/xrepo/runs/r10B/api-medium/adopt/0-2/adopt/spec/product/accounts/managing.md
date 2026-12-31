# Managing accounts

## Rules

### Anybody can sign up

A new account made this way is active and is not a superuser.
The address is not checked by sending an e-mail to it.
Signing up with an address that has an account is refused.

### Users can edit and delete their own account

They can see it and change its address and full name, but not whether it is active or a superuser.
An address that belongs to another account is refused.
A user who is not a superuser can delete their account.

### Only superusers manage other accounts

They can list all accounts, look any of them up, create, change and delete them.
They set the address, full name, password, and whether the account is active and a superuser.
An address that belongs to another account is refused.
Other users can look up only their own account.
Looking up any other is refused in the same way whether or not it exists.

### A superuser can't delete their own account

This holds for as long as they are a superuser.

### A new account made by a superuser is announced by e-mail

If the server can send e-mail, the person is sent one with their address, their password and a link to the web app.

### Deleting an account deletes its items

This is so whether users delete themselves or a superuser does it.

### The first superuser is created when the server is set up

The operator names the address and password.
If an account with that address exists already, setting up again leaves it as it is.
If there is none, for example because it was deleted, setting up creates it again.
