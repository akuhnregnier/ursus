# Signing in and forgotten passwords

## Goals

As a user I want to get into my account safely, also when I forgot my password, so that nobody else gets in and I am not locked out.

## Rules

### Signing in takes email address and password

The answer is an access token that the client sends with every further request.
A wrong password and an unknown address give the same message.
Only somebody with the right password learns that an account is deactivated.

### A sign-in lasts 8 days

After that the person signs in again.
Whoever runs the server can set another duration.

### A forgotten password is reset by email

Anyone can ask for a reset for an email address.
If an account has that address, it gets an email with a link to the web app.
The answer is the same whether such an account exists or not.

### A reset link works for 48 hours

With it a new password can be set without signing in.
A link that is altered, expired or belongs to no account is refused.
Whoever runs the server can set another duration.

### Administrators can preview the reset email

For an existing account an administrator gets the content of the reset email, including a working link, without it being sent.
