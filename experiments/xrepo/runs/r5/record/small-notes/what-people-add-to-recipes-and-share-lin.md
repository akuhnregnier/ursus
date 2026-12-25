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

## What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group. A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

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
