# The product as a whole

A team collaboration app: people form teams, start discussions and comment on them.
This spec describes the app in `apps/react-vite`; the other apps in the repository are variants of it.

## Goals

As a developer I want to see a realistic React app built in a sound way, so that I can apply its practices to my own.

As a member of a team I want one place for our discussions, so that we can talk about our topics together.

## Rules

### Past the start page, the app asks for a sign-in

The start page introduces the app, leads on to the dashboard or to signing in, and links to the source code.
A visitor who isn't signed in and opens a page of the app behind it is sent to the sign-in page.

### The menu leads to the dashboard, the discussions and the member list

The entry for the member list is shown only to an admin.
A further menu leads to the own profile and signs out.

### The dashboard says who you are

It greets the user by name, shows their role and lists things that this role can do.

### Actions on team content are confirmed by a message

Creating, changing and deleting a discussion, creating and deleting a comment, removing a member and changing the profile each show a success message.

### A refused request shows the reason

When the server refuses a request, an error message shows the reason it gave.
If the server says that the user is no longer signed in, the app loads the sign-in page instead.
If a page of the signed-in area can't load its data when it is opened, it says that something went wrong.

### Messages stay until they are closed

A message doesn't disappear by itself while the app stays loaded.

### Others' changes are not pushed to an open page

The app doesn't watch or regularly ask for changes that others make.

### Unknown addresses say so

An address that the app doesn't know shows a "not found" page with a link to the start page.
