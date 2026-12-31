# Sign-in and password recovery

## Goals

- As a user I want to get into my account, also after forgetting the password, so that I don't lose what is in it.

## Rules

### Signing in with email and password gives a token

The token stands for the account in later requests.
It is valid for 8 days, unless configured otherwise.
The server has no way to sign out a single token.

### A failed sign-in doesn't say what was wrong

An unknown email and a wrong password get the same answer.
An inactive account is told that it is inactive, but only after the right password.

### Anybody can ask for a password recovery email

With [email set up](emails.md), the answer is the same whether or not an account has that email.
If one has, a recovery link is sent to it.
The link leads to the web app.

### A recovery link sets a new password

The link is valid for 48 hours, unless configured otherwise.
The new password has 8 to 128 characters.
A link that is damaged or expired, or whose email no account has, is refused as invalid.
An inactive account can't set a new password this way.

### A superuser can see the recovery email of any account

It is shown to the superuser instead of being sent, and its link works like a sent one.
This works without email set up.
