# Discussions

## Goals

- As an admin I want to put topics before my team, so that the team can discuss them.

## Rules

### A team sees its own discussions

The list of discussions, and the page of each one, show only discussions of the user's own team.

### The list comes in pages of ten

The app doesn't sort it by title or date, and a newly created discussion comes last.
Each entry has a title and a date of creation and leads to the discussion.
The page of a discussion shows title, date, author and text.

### Admins create discussions

The app offers creating only to admins, and the backend refuses it to members.
Title and text are required.

### Admins change discussions

The backend accepts a change of title or text only from an admin, and only for a discussion of their team.

### Admins delete discussions

The app offers deleting only to admins, in the list, and the backend refuses it to members.

### Texts are formatted with markdown

The text of a discussion and of a comment is shown as formatted markdown.
Scripts in such a text are removed and don't run.
