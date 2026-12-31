# The product as a whole

A team discussion app, as built in `apps/react-vite`.
The other apps in this repository are variants of it.

## Goals

As a React developer I want a complete example app that shows good practice, so that I can take its patterns into my own work.

As a team member I want one place for my team's discussions, so that we can talk about topics together.

## Rules

### The app itself needs an account

The start page, sign-in and registration are open to anyone.
The dashboard, discussions, members and profile send a visitor who is not signed in to sign-in.

### The app does not follow what others do

Nothing tells an open page that somebody else added, changed or removed something.
It shows when the data is loaded again, at the latest after reloading the page.

### Changes are confirmed

After you create or delete a discussion or a comment, change a discussion or your profile, or remove a member, a message says that it worked.
An error that the server answers with is shown as a message with the server's text.
Messages stay until you close them or leave or reload the app.

### Deleting asks first

Deleting a discussion, a comment or a member happens only after you confirm it.

### Written text cannot run code

Discussion texts and comments can be formatted with Markdown.
Scripts in them are removed before they are shown.

### The built-in demo keeps data in your browser

When the app runs with its stand-in server inside the browser, accounts and content exist only in that browser.
Other people and other devices do not see them.
