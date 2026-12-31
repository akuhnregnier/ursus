# Discussions

## Goals

As an admin I want to put up topics for my team, so that members can respond to them.

## Rules

### A discussion belongs to the team of its author

A discussion created in the app belongs to the team of the person who created it.
After the app is loaded anew, the list and the discussion pages give a user the discussions of their own team and no other.
Opening another discussion's address then says that something went wrong.

### Admins create, change and delete discussions

The server refuses these actions to a normal member.
The app offers creating and deleting to admins only.

### A discussion has a title and a text

Both are required, when creating and when changing.

### The text is formatted Markdown

Formatting is shown, and scripts hidden in a text are not run.

### The list shows ten discussions per page

Each entry shows title and creation date and leads to the discussion.
A newly created discussion comes after all others.
The page number is part of the address.
An empty list says that there are no entries.

### A discussion page shows author, date, text and comments

A changed title or text appears on it right after saving.

### Deleting asks for confirmation

A discussion is deleted from the list, and only after the user confirms.
