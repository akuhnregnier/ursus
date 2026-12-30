# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Goals

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

## Rules

### Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

### Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

### The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user.
A user named in the request is ignored, also when an admin sends it.

### Comments, ratings and share links notify nobody

Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
Of the things in this area only timeline events do.

### No length limit on texts

The text of a comment and the subject and message of a timeline event have no maximum length in the API.

### Paged lists of comments and events

The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
A page size of -1 returns everything and page -1 the last page.

### Lists can be filtered and reordered

Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.

### Admin rights end at the group

An admin may change and delete other users' comments and events only within the admin's own group.
These calls give an admin no access to another group.

### Another group's things look missing

Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.

### Times are stored as UTC

Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.

### Recipes are named by id when something is added

Adding a comment, a timeline event or a share link names the recipe by its id in the body.
Only the rating and favourite calls and the per-recipe comment list take a slug.

### Personal and per-recipe lists are not paged

The comments of one recipe, a user's ratings and favourites and the share links are each returned complete in one answer.

### A changed text says that it was changed

Every further kind of text that people add to a recipe and can change later has editedAt, null until the wording first changes; saving the same wording leaves it as it was.
Answers otherwise seem to reply to words that were never there.

### Personal and social controls are for members of the group

The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item only to a signed-in user looking at their own group.
Visitors and members of other groups don't get these controls.

### View choices are remembered in the browser

The timeline's order and event types, and the sort choice of recipe lists, are kept in the browser's local storage.
They come back on the next visit in that browser and are not stored with the account.

### Icon buttons explain themselves on hover

The heart, the timeline button and the last-made button name their action in a tooltip: add to or remove from favourites, open the timeline, edit or made this.

### Confirmation before deleting differs by kind

Deleting a timeline event asks for confirmation first.
Deleting a comment or revoking a share link happens at once on the click.

### Date pickers start the week as the household does

The calendars for a share link's expiry, the made-this date and the last-made date start the week on the household's first day of the week, Sunday if none is set.

### Quick actions succeed without a message

Posting or deleting a comment, clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.

### Longer texts people write are shown as Markdown

Comments and timeline event messages are rendered as Markdown with unsafe content removed.

### People pick days, not times

The made-this date, the corrected last-made date and a share link's expiry are chosen as a day in a calendar; the app offers no time of day.

### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
