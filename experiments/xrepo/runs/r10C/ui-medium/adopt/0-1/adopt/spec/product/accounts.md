# Accounts

## Goals

As a person with a team I want my own account, so that my team knows who writes what and outsiders stay out.

## Rules

### Registration asks who you are

The form asks for a first name, a last name, an email address and a password of at least three characters.
Registering signs you in.
An email address that another account already has, written the same way, is refused.

### Registration founds a team or joins one

You either name a new team or pick any existing one.
Joining needs no invitation and no approval.
Everybody who registers can see the names of all teams.

### Signing in

You sign in with your email address and password.
A wrong address and a wrong password get the same message.
You stay signed in when the page is reloaded.

### The app is for signed-in members

A visitor who opens a page of the app is sent to sign in.
After signing in or registering they arrive at the page they wanted, without what followed a `?` in its address.
A signed-in member who opens the sign-in or registration page is sent on into the app.
When the server answers that you are no longer signed in, the app goes to the sign-in page.

### Signing out

Signing out leads to the sign-in page.
Signing in there leads back to the page that was left, again without what followed a `?`.

### Members keep their own profile

A member can change their first name, last name, email address and a short text about themselves.
The form requires both names and a valid email address, the text may be empty.
The role is shown, and the app offers no way to edit it.
After a change of the address, the old one no longer signs you in.
