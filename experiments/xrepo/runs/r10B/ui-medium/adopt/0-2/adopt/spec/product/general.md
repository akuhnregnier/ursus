# The whole product

## Goals

- As a React developer I want to see a working application built with good practice, so that I can apply it to my own.
- As a team I want one place to discuss topics, so that everybody in the team can follow and answer.

## Rules

### There are two roles

Whoever creates a team is its admin, and whoever joins a team is a user of it.

### The app is for signed-in people

A visitor who is not signed in and opens a page inside the app is sent to the sign-in page.
When the server answers that somebody is not signed in, the app goes to the sign-in page too.
The start page is open to everybody, and its "Get started" button leads to the dashboard or, without a sign-in, to the sign-in page.
An unknown address shows a "not found" page with a link to the start page.

### The dashboard greets and explains

It shows the person's name and role and lists what that role can do.

### Deleting asks first and is final

Deleting a discussion, a comment or a user happens only after a second, confirming click.
The app offers no way to bring it back.

### The app says what happened

Every change made inside the app is confirmed by a message.
A request that fails shows an error message with the reason, unless it fails for a missing sign-in and the app moves to the sign-in page.
A message stays until it is closed or the page is loaded anew.

### Formatted text can't run code

Discussion texts and comments are written in Markdown and shown formatted.
Whatever in them could run code is removed before it is shown.

### There are no live updates

The app doesn't watch for what others change while a page is open.

### The demo keeps its data in the browser

With the built-in stand-in server running in the browser, everything entered stays in that browser and nobody else sees it.
Used in one tab, it is still there after a reload.
