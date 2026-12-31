# The whole product

## Goals

- As a member of a team I want to discuss topics with my team, so that what we say about them stays in one place.

## Rules

### Every page under the app needs a sign-in

A visitor who is not signed in and opens the address of such a page is sent to the sign-in page.
After signing in they return to the page they asked for, without anything that stood after a question mark in its address.

### A failed request is reported

A request that the backend refuses or that doesn't get through shows an error notice with the reason.
If the backend answers that the user is not signed in, the sign-in page is loaded anew instead, and the notice is gone with it.

### Successful changes are confirmed

Creating, changing or deleting a discussion, comment, member or one's own profile shows a notice that says what happened.
Notices stay until the user closes them or the page is loaded anew.

### Forms check what was typed

A required field that is left empty, or an entry that doesn't fit, is marked with a message and nothing is sent.
Forms for new or changed things open in a side panel, which closes when the change has succeeded.
Closing the panel discards what was typed.

### Deleting asks first

Every deletion has to be confirmed in a dialog.

### Without a server the product can run on a built-in mock

A setting replaces the server with a mock that runs in the browser.
The data then stays in that browser and is still there after a reload, as long as only one tab is used.
What this spec says the backend does or refuses is what this mock does with requests as the app sends them.
