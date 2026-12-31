# Sign-in and passwords

## Goals

- As a user I want to sign in and to get back in when I forgot my password, so that I keep access to my account without asking an admin.

## Rules

### People sign in with email address and password

Other programs can sign in the same way and use the API with the access they get.

### A failed sign-in doesn't say what was wrong

An unknown address and a wrong password get the same answer.

### A sign-in lasts eight days

This is the default; after that the person signs in again.
It stops working earlier when the account is deactivated or deleted.

### A chosen password has 8 to 128 characters

This holds when a person signs up, changes or resets their password, and when an admin creates an account.

### Changing the password needs the current one

A signed-in user gives the current password, and the new one has to differ from it.

### A forgotten password is reset by email

With email set up, whoever enters the address of an account has a link sent to it, which opens the web app to choose a new password.

### Password recovery doesn't say who has an account

With email set up, the answer to a recovery request reads the same whether or not an account has that address.

### A reset link expires after 48 hours

This is the default.

### Older passwords keep working

A password stored by the earlier method (bcrypt) still signs in.
