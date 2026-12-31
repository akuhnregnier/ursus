# Sign-in

## Goals

- As a registered user I want to sign in and out, so that only I act under my name.

## Rules

### Users sign in with email and password

The email address has to match exactly, also in upper and lower case.
The sign-in form accepts only a well-formed email address and a password of at least five characters.

### A signed-in user skips the sign-in pages

Opening the sign-in or registration page while signed in leads on to the dashboard, or to the page that was asked for.

### A sign-in has no end date of its own

The app and the built-in mock set no expiry date for it.

### Signing out leads to the sign-in page

It is offered in the user menu.
Signing in again from there returns to the page where the user signed out, without anything that stood after a question mark in its address.
