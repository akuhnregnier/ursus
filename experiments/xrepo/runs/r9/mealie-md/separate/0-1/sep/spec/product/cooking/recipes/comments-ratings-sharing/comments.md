# Comments

## Rules

### Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
Deeper ones can't be read on a phone.

### Comments are left out of print

The comment section of a recipe page is not printed.

### Recipe comments

Written remarks on a recipe.

#### Comment: a text a user wrote on a recipe

A comment belongs to one recipe and one author and has a text.
The text is stored without surrounding whitespace and is never empty.

#### Writing a comment

When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
For a recipe outside the group the answer is 404 and nothing is stored.

#### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay.
A deleted comment is gone.

#### Switching comments off hides them in the app only

A new recipe takes the household's setting for disabling comments.
Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.

#### Comments stay on the recipe they were written on

A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.

### Comment calls

Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.

#### Answer to a new comment

A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
A missing recipe id or a text of only whitespace answers 422.

#### What a comment tells about its author

Each returned comment carries the author's user id, username, full name and whether the author is an administrator.

#### Comments of one recipe

The comments of one recipe can be asked for by the recipe's slug.
This list is not paged and has no promised order.

#### Per-recipe list only works in one's own household

Asking for the comments of one recipe by slug finds only recipes of the user's household.
For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.

#### Reading one comment

One comment is read by its id.
An unknown id or a comment of another group answers 404.

#### Body of a comment change

A change needs both the comment id and the new text in the body, otherwise 422.
The comment that changes is the one in the address; the id in the body is not used.

#### Changing a missing comment fails as a server error

Changing or deleting a comment that does not exist, or belongs to another group, ends in a server error rather than 404.
Nothing is changed.

#### Answer to deleting a comment

Deleting a comment answers with a success message saying that the comment was deleted, not with the removed comment.

#### Comments do not appear in the timeline by themselves

Writing a comment creates no timeline event.
The timeline event type "comment" exists apart from recipe comments.

### Comments on the recipe page

The comment section under a recipe, where people read, write and delete remarks.

#### Comment box for signed-in users

A signed-in user sees their avatar, a text box with the placeholder 'Join the Conversation' that grows with the text, and a Submit button above the comments.
Visitors without account only see the comments.

#### Blank comments cannot be submitted

Submit is disabled while the box is empty or holds only whitespace.
The text is sent without surrounding whitespace.

#### After submitting

The new comment appears at the end of the list and the box is emptied, without a success message.
The box is emptied even if saving failed, and no error is shown, so the text is lost.

#### Comment box on another group's public recipe

A signed-in user of another group who views a public recipe still sees the comment box.
Their comment is not stored, the box just empties.

#### What a comment shows

Each comment shows the author's avatar, full name and date, and its text rendered as Markdown with unsafe content removed.

#### Who is offered Delete on a comment

A Delete button stands on a comment for its author and for admins.
The comment leaves the list only when the server confirms; a failure shows no message.

#### Comments cannot be edited in the app

The recipe page offers no way to change the text of a comment, and no way to answer a particular one.

#### Comments hidden while editing and cooking

The comment section is not shown while the recipe is being edited or is in cook mode.
