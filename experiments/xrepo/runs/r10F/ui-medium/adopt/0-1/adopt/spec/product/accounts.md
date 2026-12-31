# Accounts

## Goals

- As a visitor I want my own account, so that I can take part in a team under my name.

## Rules

### Registering founds a team or joins one

A visitor gives first name, last name, email, password and either the name of a new team or one existing team.
All of these are required.
Anyone can join any existing team, without an invitation, so the names of all teams can be seen without signing in.
An email that already has an account, written exactly the same, is refused.

### Users sign in with email and password

This works for an account with a usual email address that no other account uses and a password of at least five characters.
A wrong password and an unknown email get the same message.
A signed-in user stays signed in when the page is loaded anew.

### The pages of the app need a signed-in user

A visitor who opens one is sent to sign in.
After signing in or registering they arrive on the page they wanted, though not necessarily on the same page of a list, and otherwise on the dashboard.
A signed-in user who opens the sign-in or registration page is sent on in the same way.
The start page is open to everyone and its "Get started" button leads to the dashboard or to sign-in.

### Signing out leads to the sign-in page

Signing in again from there returns to the page that was left.

### Users can change their own name, email and bio

First name, last name and a well-formed email are required, and the bio may be empty.
The profile page shows the new values at once, along with the role.

### There is no way to change a password or to delete one's own account

The app offers neither, and no way to recover a forgotten password.
