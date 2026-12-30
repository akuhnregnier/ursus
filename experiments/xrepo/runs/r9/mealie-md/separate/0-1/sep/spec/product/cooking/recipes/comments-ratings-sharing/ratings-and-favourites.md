# Stars and hearts

## Rules

### Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

### Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
People stop rating when every tap is announced to the household.

### A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
A star rating once lost can't be reconstructed.

### An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
A single five looked like a family favourite.

### Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

### Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

#### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
A rating of 0 counts as no rating.
The API sets no bounds on the number.

#### Rating a recipe

A user sets a rating or the favourite mark of a recipe, named by slug or id.
Whichever of the two the request leaves out stays as it was.
An unknown recipe is answered with 404.

#### Marking and listing favourites

A user adds a recipe to their favourites or removes it, and lists their favourites.
An unknown recipe is answered with 404.

#### Ratings and favourites are one's own

A user reads and sets only their own ratings and favourites.
Naming another user is answered with 403, for admins too.

#### A recipe's rating is the average of its users' ratings

A recipe shows the average of the ratings above 0 that users of all households gave it.
Writing the recipe's rating directly does not change it.

#### Sorting and filtering by rating prefers one's own

When recipes are sorted or filtered by rating, a signed-in user's own rating above 0 counts for a recipe, otherwise its average.
Visitors without account get the average.

#### A rating that comes with a new recipe is its creator's

When a new recipe comes with a rating, as an imported one can, that rating becomes the creating user's own rating of it, not marked as favourite.

### Rating and favourite calls

A signed-in user sets and reads their own ratings and favourites of recipes.

#### Listing one's ratings

A user lists all their rating records or only the favourites, unpaged and in no promised order.
The list includes records that hold neither a rating nor a favourite mark.

#### Reading one's record for a recipe

A user reads their record for one recipe by recipe id and gets recipe, rating and favourite mark.
Without a record the answer is 404.

#### Removing a rating

Sending null or nothing for the rating keeps the old one; a rating is taken back by sending 0, which is stored as 0.

#### Records are not removed

Removing a favourite only unmarks it and keeps the rating.
Doing so for a recipe never rated or marked creates an empty record.

#### Setting returns no record

Setting a rating or favourite answers 200 without the record; to see the result it has to be read.

#### Recipe without ratings

When the last rating above 0 of a recipe is set to 0, the recipe has no rating again.
Favourite marks do not count in the average.

### Stars in the app

The star ratings on the recipe page and on recipe cards, and sorting by them.

#### Rating by clicking stars

A member of the group rates by clicking one of five whole stars on the recipe page; it is saved at once, with no confirmation message.
The favourite mark is left as it was.

#### Clicking the same star removes the rating

Clicking the value that is already one's rating removes it.

#### Star preview only with a mouse

Stars preview the value under the pointer only on devices with a mouse or similar; on touch devices they show the stored value.

#### Stars on recipe cards are read-only

Recipe cards show five stars that cannot be clicked.
Fractions from a quarter star up are drawn as a half star.

#### Sorting a recipe list by rating

Choosing Rating in a recipe section's sort menu starts with the highest first and unrated recipes last.
Choosing it again reverses the order, and unrated recipes then come first.

#### Sorting a recipe list by last made

Choosing Last Made in a recipe section's sort menu starts with the most recently made first and never-made recipes last; choosing it again reverses both.
The item is offered only to members of the group.

### Favourites in the app

The heart buttons and the ways to get to one's favourite recipes.

#### Heart toggles a favourite

A filled heart marks a favourite, an outline one that is not; clicking adds or removes it without a message.
Members of the group get it on recipe cards and in the recipe page's toolbar.

#### Favorite Recipes link in the sidebar

Under their name in the sidebar, members of the group have a 'Favorite Recipes' link that opens the recipe list filtered to their favourites.
It is marked active only while exactly that filter applies.

#### Old favourites address

A user's favourites page address redirects a signed-in user to the recipe list filtered to that user's favourites, replacing the history entry.

#### Filtering by anyone's favourites

The recipe filter has a Favorites field where members of the group pick one or more users, so they can see what others marked.
The field is not offered to outsiders.
