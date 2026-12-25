# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin. Everybody else in the group may read it.

Applies to: Recipe comments, Recipe timeline.

## Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place. If it hangs on what was deleted, that leaves an empty place behind or the rest moves up. The one exception is a recipe: it goes with all that was written about it.

Applies to: the whole product.

## What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer. A date more than 180 days ahead is refused with 422. Share links of recipes are older and keep their 30 days.

Applies to: Households.

## Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time. Deeper ones can't be read on a phone.

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it. Otherwise nobody understands why the dish came out differently.

Applies to: Recipes.

## Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

## Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user. Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

Applies to: Comment calls, Timeline event calls, Rating and favourite calls, Share link management calls, Share link visitor calls.

## The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user. A user named in the request is ignored, also when an admin sends it.

Applies to: Comment calls, Timeline event calls.

## Comments, ratings and share links notify nobody

Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification. Of the things in this area only timeline events do.

Applies to: Comment calls, Rating and favourite calls, Share link management calls.

## No length limit on texts

The text of a comment and the subject and message of a timeline event have no maximum length in the API.

Applies to: Comment calls, Timeline event calls.

## Paged lists of comments and events

The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page. A page size of -1 returns everything and page -1 the last page.

Applies to: Comment calls, Timeline event calls.

## Lists can be filtered and reordered

Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction. An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.

Applies to: Comment calls, Timeline event calls.

## Admin rights end at the group

An admin may change and delete other users' comments and events only within the admin's own group. These calls give an admin no access to another group.

Applies to: Comment calls, Timeline event calls.

## Another group's things look missing

Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.

Applies to: Comment calls, Timeline event calls, Share link management calls.

## Times are stored as UTC

Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.

Applies to: Timeline event calls, Share link management calls.

## Recipes are named by id when something is added

Adding a comment, a timeline event or a share link names the recipe by its id in the body. Only the rating and favourite calls and the per-recipe comment list take a slug.

Applies to: Comment calls, Timeline event calls, Rating and favourite calls, Share link management calls.

## Personal and per-recipe lists are not paged

The comments of one recipe, a user's ratings and favourites and the share links are each returned complete in one answer.

Applies to: Comment calls, Rating and favourite calls, Share link management calls.

## A changed text says that it was changed

Every further kind of text that people add to a recipe and can change later has editedAt, null until the wording first changes; saving the same wording leaves it as it was. Answers otherwise seem to reply to words that were never there.

## Nothing is recorded as cooked in the future

Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422. A mistyped year kept such an entry at the top of the history.

## Reading through a share link writes nothing on the recipe

Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification. Link previews open links by themselves, so people were told about visits nobody made.

## Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event. People stop rating when every tap is announced to the household.

## A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0. A star rating once lost can't be reconstructed.

## An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it. A single five looked like a family favourite.

## A revoked link closes everything it opened

Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise. People revoke a link because they want it closed now, not after a cache or a daily task.

Applies to: Public access and the group's pages.

## A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation. A copy claimed to have been cooked for years.

Applies to: Recipes.

## Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day. Two people at one table both tapped, and the history counted two dinners.

Applies to: Meal plan.

## Moving to another household takes nothing away

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were. A family that reorganised its households expected to find everything again.

Applies to: Households, Users and signing in, Administration and scheduled tasks.

## Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z. Times without a zone were shown hours off, and evening entries landed on the next day.

Applies to: the whole product, Meal plan, Shopping lists.

## Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422. Blank entries looked like a fault and could hardly be tapped to remove them.

Applies to: the whole product, Cookbooks and organizers, Shopping lists.

## What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap. A remote picture tells its host who is reading, and breaks when it moves.

Applies to: the whole product, Recipes, Public access and the group's pages.

## Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead. Logs get pasted into bug reports.

Applies to: the whole product, Administration and scheduled tasks, Public access and the group's pages.

## Personal and social controls are for members of the group

The app offers the heart, clickable stars, the timeline button, last made and the card menu with its share item only to a signed-in user looking at their own group. Visitors and members of other groups don't get these controls.

Applies to: Timeline views, Made this and last made, Stars in the app, Favourites in the app, Sharing from the app.

## View choices are remembered in the browser

The timeline's order and event types, and the sort choice of recipe lists, are kept in the browser's local storage. They come back on the next visit in that browser and are not stored with the account.

Applies to: Timeline views, Stars in the app.

## Comments are left out of print

The comment section of a recipe page is not printed.

Applies to: Comments on the recipe page.

## Icon buttons explain themselves on hover

The heart, the timeline button and the last-made button name their action in a tooltip: add to or remove from favourites, open the timeline, edit or made this.

Applies to: Favourites in the app, Timeline views, Made this and last made.

## Confirmation before deleting differs by kind

Deleting a timeline event asks for confirmation first. Deleting a comment or revoking a share link happens at once on the click.

Applies to: Comments on the recipe page, Timeline views, Sharing from the app.

## Date pickers start the week as the household does

The calendars for a share link's expiry, the made-this date and the last-made date start the week on the household's first day of the week, Sunday if none is set.

Applies to: Sharing from the app, Made this and last made.

## Quick actions succeed without a message

Posting or deleting a comment, clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.

Applies to: Comments on the recipe page, Stars in the app, Favourites in the app, Sharing from the app.

## Longer texts people write are shown as Markdown

Comments and timeline event messages are rendered as Markdown with unsafe content removed.

Applies to: Comments on the recipe page, Timeline views.

## Timeline photos can be cropped before they are saved

Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.

Applies to: Timeline views, Made this and last made.

## People pick days, not times

The made-this date, the corrected last-made date and a share link's expiry are chosen as a day in a calendar; the app offers no time of day.

Applies to: Made this and last made, Sharing from the app.

## What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group. A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

## Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

Applies to: Comment calls, Timeline event calls, Rating and favourite calls, Share link management calls.

## Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey. Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

Applies to: Stars in the app.

## Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public. Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

Applies to: Sharing from the app.

## Recipe comments

Written remarks on a recipe.

### Comment: a text a user wrote on a recipe

A comment belongs to one recipe and one author and has a text. The text is stored without surrounding whitespace and is never empty.

### Writing a comment

When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe. For a recipe outside the group the answer is 404 and nothing is stored.

Follows: Comment: a text a user wrote on a recipe.

### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay. A deleted comment is gone.

Follows: Comment: a text a user wrote on a recipe.

### Switching comments off hides them in the app only

A new recipe takes the household's setting for disabling comments. Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.

### Comments stay on the recipe they were written on

A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.

Follows: Comment: a text a user wrote on a recipe.

## Recipe timeline

The dated history of a recipe: its creation, the times it was made, and what people noted.

### Timeline event: something that happened to a recipe at a time

An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.

### A new recipe starts its timeline

Creating a recipe adds a system event to it saying that it was created.

Follows: Timeline event: something that happened to a recipe at a time.

### Adding a timeline event

A user adds an event to a recipe of the group. It is stored in their name even if the request names another user, and without a time it gets the time of the request. For a recipe not in the group the answer is 404.

Follows: Timeline event: something that happened to a recipe at a time.

### Changing or deleting a timeline event

Subject, message and image of an event can be changed; its time stays. Removing the image deletes its files. A deleted event is gone.

Follows: Timeline event: something that happened to a recipe at a time.

### A timeline event can carry an image

An uploaded image is kept with the event, which then says it has one. Its media address serves it without signing in.

Follows: Timeline event: something that happened to a recipe at a time.

### Generated event subjects are read in the reader's language

Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request. Subjects people typed are returned as stored.

Follows: Timeline event: something that happened to a recipe at a time.

Builds on: Planned recipes enter the recipe history.

### Timeline changes notify the recipe's household

Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.

Builds on: Adding a timeline event.

## Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an optional rating and whether it is a favourite. A rating of 0 counts as no rating. The API sets no bounds on the number.

### Rating a recipe

A user sets a rating or the favourite mark of a recipe, named by slug or id. Whichever of the two the request leaves out stays as it was. An unknown recipe is answered with 404.

Follows: Rating and favourite: one record per user and recipe.

### Marking and listing favourites

A user adds a recipe to their favourites or removes it, and lists their favourites. An unknown recipe is answered with 404.

Follows: Rating and favourite: one record per user and recipe.

### Ratings and favourites are one's own

A user reads and sets only their own ratings and favourites. Naming another user is answered with 403, for admins too.

Follows: Rating and favourite: one record per user and recipe.

### A recipe's rating is the average of its users' ratings

A recipe shows the average of the ratings above 0 that users of all households gave it. Writing the recipe's rating directly does not change it.

Follows: Rating and favourite: one record per user and recipe.

### Sorting and filtering by rating prefers one's own

When recipes are sorted or filtered by rating, a signed-in user's own rating above 0 counts for a recipe, otherwise its average. Visitors without account get the average.

Builds on: A recipe's rating is the average of its users' ratings.

### A rating that comes with a new recipe is its creator's

When a new recipe comes with a rating, as an imported one can, that rating becomes the creating user's own rating of it, not marked as favourite.

Follows: Rating and favourite: one record per user and recipe.

## Share links

Links that show one recipe to whoever holds them.

### A share link opens its recipe to anyone, whatever the privacy settings

Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public. The link opens that one recipe and nothing else, until it expires or is revoked.

Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.

### Share link: time-limited access to one recipe

A share link belongs to a group, points to one recipe and has an expiry time. Its creator may choose that time; without one it is 30 days after creation. There is no maximum.

### Making a share link

Any user of the group makes a share link for a recipe of any of its households. For a recipe of another group the answer is 404.

Follows: Share link: time-limited access to one recipe.

### Listing and revoking share links

Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it. A revoked link opens nothing. Links of other groups cannot be read or revoked.

Follows: Share link: time-limited access to one recipe.

### Opening a share link shows the recipe

Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.

Follows: Share link: time-limited access to one recipe.

### A shared recipe can be downloaded

A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.

Builds on: Opening a share link shows the recipe.

### A shared link's web page describes the recipe

The web page of a valid link carries the recipe's structured data for link previews and importers. For an unknown or expired link it answers 404 and does not name the recipe.

Follows: Share link: time-limited access to one recipe.

### Expired share links stop working and are removed

An expired link is answered with 404 and deleted when somebody opens it. A daily task deletes all expired links.

Follows: Share link: time-limited access to one recipe.

## Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links. Deleting a user removes their comments, timeline events, ratings and favourite marks.

## Comment calls

Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.

### Answer to a new comment

A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author. A missing recipe id or a text of only whitespace answers 422.

### What a comment tells about its author

Each returned comment carries the author's user id, username, full name and whether the author is an administrator.

### Comments of one recipe

The comments of one recipe can be asked for by the recipe's slug. This list is not paged and has no promised order.

### Per-recipe list only works in one's own household

Asking for the comments of one recipe by slug finds only recipes of the user's household. For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.

Builds on: Comments of one recipe.

### Reading one comment

One comment is read by its id. An unknown id or a comment of another group answers 404.

### Body of a comment change

A change needs both the comment id and the new text in the body, otherwise 422. The comment that changes is the one in the address; the id in the body is not used.

### Changing a missing comment fails as a server error

Changing or deleting a comment that does not exist, or belongs to another group, ends in a server error rather than 404. Nothing is changed.

### Answer to deleting a comment

Deleting a comment answers with a success message saying that the comment was deleted, not with the removed comment.

### Comments do not appear in the timeline by themselves

Writing a comment creates no timeline event. The timeline event type "comment" exists apart from recipe comments.

## Timeline event calls

Signed-in users list, read, add, change and delete timeline events and upload an image for an event.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name. Listing and reading one event translate them; the answers to adding, changing and deleting return the stored form.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.

Applies to: Timeline event calls.

### Fields of a new event

A new event needs a recipe id, a subject and a type of system, info or comment, else 422. Any user may choose any of the three types. It is answered with 201.

### Event time is free

The time of a new event may be given as any past or future moment and is stored as UTC.

### Events are listed by creation, not by event time

Without a sort field the event list is ordered by when events were entered, so a backdated event appears as the newest. Ordering by event time has to be asked for.

Builds on: Paged lists of comments and events.

### Event list covers the group

The event list without a filter holds the events of all recipes of the group, from all its households and users.

### Events show the recipe's household

A returned event names its group and household. They are those of the recipe, also when someone of another household added it.

### Adding an event does not mark the recipe as made

Adding a timeline event through the API leaves the last-made date of the recipe unchanged, whatever the event says.

### Left-out fields stay on change

A change of an event must send the subject. A message or image state that is left out or sent as null stays as it was, so a message is cleared only by sending an empty text.

### What a change cannot touch

A change cannot move an event to another recipe or user or change its type. These stay whatever the request contains.

### Deleting an event returns it

Deleting an event answers with the removed event and deletes its image folder.

### What an event notification carries

The notification for a timeline change is of the kind recipe updated and names the recipe with a link. Its data says whether the event was created, updated or deleted and gives the recipe's slug and the event's id.

### Missing translations fall back to English

A generated meal subject that has no translation in the requested language is returned in US English. A subject of type info that is not such a key is returned as stored.

Builds on: Generated subjects are stored as text keys.

## Timeline event images

Pictures uploaded to timeline events are converted, stored with the recipe and served from media addresses.

### Uploading an event image

An image is uploaded as a file together with a file extension, both required. The answer only says that the event now has an image.

### Three sizes are stored

Every uploaded event image is saved as WebP in three versions: at most 2048 pixels on the longer side, at most 1024, and a small center-cropped square. The uploaded file itself is not kept.

### A broken upload keeps the old image

If the uploaded file cannot be read as an image the request fails, and an image the event already had stays unchanged.

### Replacing an image is silent

Uploading a new image over an existing one replaces the files and sends no notification; only the first image does.

### The image mark can be set without a file

Adding or changing an event may set it to "has image" without any upload. The event then claims an image that its media address does not find. A new event is marked as without image unless said otherwise.

### Addresses of event images

The image is fetched by recipe id, event id and one of the three version names, always as WebP. A version that does not exist answers 404 and any other file name is refused.

## Rating and favourite calls

A signed-in user sets and reads their own ratings and favourites of recipes.

### Listing one's ratings

A user lists all their rating records or only the favourites, unpaged and in no promised order. The list includes records that hold neither a rating nor a favourite mark.

### Reading one's record for a recipe

A user reads their record for one recipe by recipe id and gets recipe, rating and favourite mark. Without a record the answer is 404.

### Removing a rating

Sending null or nothing for the rating keeps the old one; a rating is taken back by sending 0, which is stored as 0.

### Records are not removed

Removing a favourite only unmarks it and keeps the rating. Doing so for a recipe never rated or marked creates an empty record.

### Setting returns no record

Setting a rating or favourite answers 200 without the record; to see the result it has to be read.

### Recipe without ratings

When the last rating above 0 of a recipe is set to 0, the recipe has no rating again. Favourite marks do not count in the average.

## Share link management calls

Signed-in users create, list, read and delete the share links of their group.

### Answer to a new share link

Creating a link needs the recipe id and optionally an expiry time. It is answered with 201 and the link with its id, expiry, creation time and the whole recipe.

### An expiry in the past is accepted

A link can be created with an expiry time that has already passed. The call succeeds, and the link never opens.

### Several links per recipe

Each creation makes a new link with its own random id; existing links of the recipe stay valid.

### Links cannot be changed

There is no call to change a link. A different expiry needs a new link.

### Listing links

The list is not paged and gives recipe id, expiry and creation time of each link without the recipe itself. The full list is newest first; the list for one recipe has no promised order and is empty for a recipe of another group.

### Expired links remain listed

The signed-in list and single read also return links that have expired but have not yet been purged.

## Share link visitor calls

Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.

### Visitors see commenters

The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenters.

### Refusals to visitors

An unknown, revoked or expired link answers 404 "Token Not Found" for both the recipe data and the zip. A link id that is not a UUID answers 422.

### Opening an expired link removes it

When a visitor asks for the data or zip of an expired link, the link is deleted at once. The web page answers 404 and leaves the link in place.

### Contents of the shared zip

The zip is named after the recipe's slug and holds one JSON file of the recipe and, if present, the full-size image. Other assets and timeline images are not in it.

### The group in a shared page address is not checked

The web page of a share link is found by the link id alone; the group name in the address does not have to be the link's group.

## What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites. Share links remain, since they record no creator.

### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

Builds on: Deleting a user removes their additions.

### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.

## Marking as made adds no event

Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event. Any user of the group may do it, also for another household's recipe.

## Comments on the recipe page

The comment section under a recipe, where people read, write and delete remarks.

### Comment box for signed-in users

A signed-in user sees their avatar, a text box with the placeholder 'Join the Conversation' that grows with the text, and a Submit button above the comments. Visitors without account only see the comments.

### Blank comments cannot be submitted

Submit is disabled while the box is empty or holds only whitespace. The text is sent without surrounding whitespace.

Builds on: Comment box for signed-in users.

### After submitting

The new comment appears at the end of the list and the box is emptied, without a success message. The box is emptied even if saving failed, and no error is shown, so the text is lost.

Builds on: Comment box for signed-in users.

### Comment box on another group's public recipe

A signed-in user of another group who views a public recipe still sees the comment box. Their comment is not stored, the box just empties.

Builds on: After submitting.

### What a comment shows

Each comment shows the author's avatar, full name and date, and its text rendered as Markdown with unsafe content removed.

### Who is offered Delete on a comment

A Delete button stands on a comment for its author and for admins. The comment leaves the list only when the server confirms; a failure shows no message.

### Comments cannot be edited in the app

The recipe page offers no way to change the text of a comment, and no way to answer a particular one.

### Comments hidden while editing and cooking

The comment section is not shown while the recipe is being edited or is in cook mode.

## Timeline views

The recipe's timeline dialog and the group-wide timeline page, with their filters and event actions.

### Timeline button on the recipe page

A button in the recipe's toolbar opens a dialog with that recipe's timeline. It is hidden while the recipe is being edited.

### Group timeline page

The sidebar's Timeline entry opens a page titled '<group name> Global Timeline' with the events of all recipes of the group. It requires signing in as a member of that group.

### Oldest first by default

Both timeline views list events by their time, oldest first until the user changes it. The filter menu offers 'Sort descending' or 'Sort ascending', and choosing it reloads the list from the start.

### Filtering by event type

The filter menu toggles Comment, Info and System events, all on by default. A badge on the Filter button counts the types switched off.

### Events load while scrolling

The timeline loads 32 events at a time and fetches more as the user scrolls towards the end. A loader with a loading-events text shows while it waits.

### Empty timeline

When there is nothing to show, the view says 'No events found. Try adjusting your search filters.'

### What an event shows

An event shows its author's avatar, date, subject, an icon for its type, its image and its message rendered as Markdown. On small screens the date stands at the top and the subject below; an image that fails to load is hidden.

### Group timeline leads to the recipes

On the group timeline each event also shows a card of its recipe, and clicking the event opens the recipe. The dialog on a recipe page shows no such cards.

Builds on: Group timeline page.

### Who is offered Edit and Delete on an event

The menu with Edit and Delete appears only on one's own events that are not system events. Admins get no menu on other people's events, although the server would let them change them.

### Editing an event

The edit dialog changes subject and message and can upload, crop or remove the image; the event's date cannot be changed. Pressing Enter does not submit. Success shows an 'updated' message, failure 'something went wrong'.

Builds on: Who is offered Edit and Delete on an event.

### Text is saved even if the image fails

When an edit saves the text but the new image cannot be uploaded, the changed text stays and a 'something went wrong' message is shown.

Builds on: Editing an event.

### Deleting an event

After confirming 'Are you sure you want to delete this event?', the event disappears from the list with a success message. If the server refuses, it stays and 'something went wrong' is shown.

Builds on: Who is offered Edit and Delete on an event.

## Made this and last made

The last-made button on the recipe page and the dialogs behind it.

### Last made on the recipe page

Members of the group see a button with the date their household last made the recipe, or 'Never'. It appears once that date has been loaded.

### Made this dialog

Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button. Pressing Enter does not submit.

Builds on: Last made on the recipe page.

### What made this records

Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time. The subject is written in the app language of the person submitting.

Builds on: Made this dialog.

### Made this only moves last made forward

The household's last-made date is set to the chosen day only if it is later than the current one, or there is none. Recording an older cooking adds the event and leaves the date.

Builds on: What made this records.

### Including linked recipes

For a recipe that uses other recipes as ingredients, the dialog lists them, none ticked. Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.

Builds on: What made this records, Made this only moves last made forward.

### Messages after made this

Success shows 'Added to timeline'. If the event cannot be created, 'Failed to add to timeline' is shown, nothing else is recorded and the dialog closes with its input cleared.

Builds on: Made this dialog.

### Some failures after made this are not reported

If the event was created but the image upload or the last-made update is rejected by the server, the app still reports 'Added to timeline' and the button may show a date that was not saved.

Builds on: Messages after made this.

### Correcting last made while editing

In edit mode the button shows a pencil and opens a calendar. Saving sets the household's last made to the end of the chosen day, earlier dates included, without adding a timeline event. When there is a date, a Clear button removes it, so the button reads 'Never'.

Builds on: Last made on the recipe page.

### Made this stays where comments are off

Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.

Builds on: Made this dialog.

## Stars in the app

The star ratings on the recipe page and on recipe cards, and sorting by them.

### Rating by clicking stars

A member of the group rates by clicking one of five whole stars on the recipe page; it is saved at once, with no confirmation message. The favourite mark is left as it was.

Builds on: Own rating first, average in grey.

### Clicking the same star removes the rating

Clicking the value that is already one's rating removes it.

Builds on: Rating by clicking stars.

### Star preview only with a mouse

Stars preview the value under the pointer only on devices with a mouse or similar; on touch devices they show the stored value.

Builds on: Rating by clicking stars.

### Stars on recipe cards are read-only

Recipe cards show five stars that cannot be clicked. Fractions from a quarter star up are drawn as a half star.

Builds on: Own rating first, average in grey.

### Sorting a recipe list by rating

Choosing Rating in a recipe section's sort menu starts with the highest first and unrated recipes last. Choosing it again reverses the order, and unrated recipes then come first.

### Sorting a recipe list by last made

Choosing Last Made in a recipe section's sort menu starts with the most recently made first and never-made recipes last; choosing it again reverses both. The item is offered only to members of the group.

## Favourites in the app

The heart buttons and the ways to get to one's favourite recipes.

### Heart toggles a favourite

A filled heart marks a favourite, an outline one that is not; clicking adds or removes it without a message. Members of the group get it on recipe cards and in the recipe page's toolbar.

### Favorite Recipes link in the sidebar

Under their name in the sidebar, members of the group have a 'Favorite Recipes' link that opens the recipe list filtered to their favourites. It is marked active only while exactly that filter applies.

### Old favourites address

A user's favourites page address redirects a signed-in user to the recipe list filtered to that user's favourites, replacing the history entry.

### Filtering by anyone's favourites

The recipe filter has a Favorites field where members of the group pick one or more users, so they can see what others marked. The field is not offered to outsiders.

## Sharing from the app

The share menu item, the share dialog with its links and QR codes, and other places that make links.

### Sharing the normal address

The address goes to the device's share sheet where there is one, else to the clipboard with 'Recipe link copied to clipboard' or a failure message.

Builds on: Fully public recipes are shared by their normal address.

### Expiry preset in the share dialog

Each time the dialog opens, the expiry is preset to 30 days from now, with the hint 'Default 30 Days'. A day picked in the calendar makes the link expire at the start of that day, so picking today gives a link that has already expired.

### Making a link

The New button makes a link with the chosen expiry and adds it to the list in the dialog. Nothing is copied and no message appears.

Builds on: Expiry preset in the share dialog.

### Links listed in the dialog

The dialog lists the recipe's links, whoever made them, each shown by its expiry date with buttons to revoke, copy and show a QR code.

### Clicking a link shares it

Clicking a link's row opens the device's share sheet with the recipe name and link; without one the link is copied. Copying, from a row or its copy button, reports 'Recipe link copied to clipboard', a copy failure, or that the clipboard is not supported.

Builds on: Links listed in the dialog.

### Revoking from the dialog

The delete button removes the link from the list at once, without checking whether the server accepted it.

Builds on: Links listed in the dialog.

### QR code of a link

The QR button replaces the dialog's content with the code and a note to scan it with a phone camera. Back returns to the list, Download saves a 1024 by 1024 PNG named after the recipe, and reopening the dialog starts at the list.

Builds on: Links listed in the dialog.

### Downloading a recipe makes a share link

The menu's Download item creates a share link with the default 30 days and downloads the zip through it, so the link then shows in the share dialog. If none can be made, 'something went wrong' is shown.

### Recipe actions can carry a share link

A link-type recipe action whose address asks for a share link creates one with the lifetime the action names and opens the address in a new tab. If it cannot be made, the tab is closed again and 'something went wrong' is shown.

## Shared recipe page

The page a share link opens in the browser.

### A shared link shows the recipe page

The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.

### Invalid link in the browser

If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.

Builds on: A shared link shows the recipe page.

### Comments on the shared page

The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.

Builds on: A shared link shows the recipe page.
