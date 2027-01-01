# Seams between the parts

## Constraints

### A request has only the rights its account has at that moment

Between: users -> all

A session token and an API token name an account.
Its group, household, permissions and administrator flag are read at each request, so a move, a withdrawn permission or a deletion counts from the next one.
A password change also ends the sessions from before it, [but no API token](../product/accounts/users/passwords-and-api-tokens.md#a-password-change-ends-sessions-but-not-api-tokens).

Not promised: signing out or a locked account ends any token.
Share links, invitations, the calendar feed address and media addresses work for whoever has them, whatever becomes of the account that made or saw them.

Verified by: integration test

### A person's recipes, planned meals and shopping lists are in the household the person is in now

Between: users -> recipes, meal-plan, shopping-lists, households, public-access

None of the three stores a household of its own: a move takes them all along, past meals and list items included.
A recipe then follows the new household's privacy and edit lock, so it can become public or stop being public.
What was set up for a household stays in it: cookbooks, plan rules, webhooks, notifiers, recipe actions, invitations, the feed address, last-made dates and what is on hand.
What the person [added to recipes stays theirs](../product/general.md#moving-to-another-household-takes-nothing-away).

Not promised: anybody in either household is told.

Verified by: integration test

### A deleted account takes its plan and lists with it, but not its recipes

Between: users -> recipes, meal-plan, shopping-lists, comments-ratings-sharing

The recipes [pass to another user of their group](../product/accounts/administration/managing-users-and-households.md#a-deleted-users-recipes-pass-to-another-member-of-the-group), and with that into that user's household.
The meal plan entries and shopping lists of the account are removed, and so are its comments, timeline events, ratings, favourites and API tokens.
Share links stay.

Not promised: a recipe has an owner when its group has no other user.
Average ratings are worked out anew.

Verified by: integration test

### A deleted recipe is gone from every part

Between: recipe-basics -> meal-plan, shopping-lists, comments-ratings-sharing, public-access

Its meal plan entries, past ones too, are removed with it, as are its comments, timeline events, ratings, favourites and share links.
Shopping lists drop their record of it and keep the items.
An ingredient of another recipe that referred to it stays, without the reference.
Its pictures and files are removed, so their addresses answer 404.

Not promised: amounts on a list are lowered.

Verified by: integration test

### Making something private closes its public pages and lists

Between: public-access -> households, recipes, cookbooks-organizers

Public lists, suggestions, public cookbooks and link previews for visitors judge [the privacy settings](../product/cooking/public-access/general.md#public-visibility-what-an-anonymous-visitor-may-see) at each request, by the household the recipe or cookbook is in then.
A change therefore counts from the next request.

Not promised: it closes pictures, files or share links.
Organizers, foods and labels [stay public with their group](../product/cooking/public-access/exploring-public-groups.md#organizers-foods-and-labels-are-public-with-their-group).

Verified by: integration test

### Pictures and files are open to whoever has their address

Between: recipe-basics -> public-access, comments-ratings-sharing, users

Recipe pictures, timeline pictures, recipe files and profile pictures are served without sign-in and without looking at any privacy setting.
Link previews and shared pages rely on this.

Not promised: an address stops working when something is made private, or when a share link ends.
A recipe change that only sends an empty image [leaves the picture files](../product/cooking/recipes/recipe-basics/pictures-files-exports.md#sending-an-empty-image-in-an-update).

Verified by: integration test

### A share link gives its one recipe as it is now, until it expires or is revoked

Between: comments-ratings-sharing -> public-access, households

Privacy settings don't matter.
Every request for the data, the zip or the page looks the link up again, and a revoked or expired one answers 404.
The data holds the recipe's comments with [what they tell about their authors](../product/cooking/recipes/comments-ratings-sharing/comments.md#what-a-comment-tells-about-its-author).

Not promised: what somebody already downloaded, or a picture address they kept, is taken back.

Verified by: integration test

### A recipe lock guards the recipe, not what other parts attach to it

Between: recipe-basics -> comments-ratings-sharing, meal-plan, shopping-lists

The [recipe's lock and its household's lock](../product/cooking/recipes/recipe-basics/general.md#who-may-change-a-recipe) decide who changes the recipe itself.
Commenting, adding to the timeline, rating, sharing, planning, putting on a list and recording when it was made don't ask them.

Verified by: integration test

### Records between parts survive a rename

Between: all -> all

Meal plan entries, list records, comments, events, share links and last-made dates hold a recipe by its id.
What a household has on hand, and the recipes of an organizer, are linked by id too, also where the API names them by slug.
Renaming therefore breaks none of these.

Not promised: anything about addresses and API calls that use a slug.

Verified by: integration test

### Saved filters are never rewritten

Between: cookbooks-organizers -> meal-plan, foods-units-labels, households, users

Cookbooks and meal plan rules keep their query filter as text and apply it to the recipes as they are when read.
A condition that names something by id survives its renaming.
Deleting or merging what it names changes no filter: the id stays, and no recipe has the removed entry any more.

Not promised: a condition by name survives a rename.
A cookbook or rule selects what it did before a deletion or merge.

Verified by: integration test

### Shopping lists don't follow later changes of a recipe or of the plan

Between: shopping-lists -> recipes, meal-plan

A list item records how much each recipe needed when it was added.
Changing the recipe, or changing, moving or removing a planned meal, changes no item.
Taking a recipe off a list subtracts what was recorded, not what the recipe says now.

Not promised: an item keeps the old name of its food or unit, as it refers to the entry itself.

Verified by: integration test

### A deleted food, unit or label leaves what used it in place

Between: foods-units-labels -> recipes, shopping-lists

A deleted food or unit leaves the recipes' ingredient lines, which lose the food or unit and keep their quantity and text.
A deleted label leaves its foods and list items without a label, and leaves every list's label order.

Not promised: what happens to shopping list items of a deleted food or unit.

Verified by: integration test

### A merge of foods, units or labels carries its users over

Between: foods-units-labels -> recipes, shopping-lists

[Merging foods or units](../product/cooking/foods-units-labels/merging-and-seeding.md#merging-duplicates) moves every ingredient line and list item to the one that stays.
Merging labels moves foods, list items and the place in each list's label order.

Not promised: amounts are converted or items combined.
On-hand marks of the removed food are taken over, or anybody is notified.

Verified by: integration test

### A deleted or merged organizer costs no recipe

Between: cookbooks-organizers -> recipes

Deleting a category, tag or tool takes it off every recipe, and the recipes stay.
Merging puts the one that stays on every recipe of the removed one, once.

Not promised: households that owned a merged-away tool own the target, or a merge is announced.

Verified by: integration test

### A new group label appears on every shopping list

Between: foods-units-labels -> shopping-lists

[Every list of the group follows the labels](../product/cooking/foods-units-labels/stored-data-and-api.md#every-shopping-list-of-the-group-follows-the-labels), also those of other households and for seeded labels.

Verified by: integration test

### On hand is judged for the household that is shopping

Between: foods-units-labels -> shopping-lists, recipes

A food is shared by the group, and each household has its own mark that it is on hand.
Adding a whole recipe to a list skips what the list's household has on hand, also when the recipe is another household's.

Not promised: only a household's own members set its mark, as [an organizer can set any](../product/cooking/foods-units-labels/stored-data-and-api.md#an-organizer-can-set-any-households-on-hand-mark).

Verified by: integration test

### When a recipe was last made is one date per household

Between: recipe-basics -> meal-plan, query-filters, comments-ratings-sharing

The made-this dialog, the last-made call and the daily recipe history write the date of one household only.
Filtering and sorting by it read the date of the requester's household, [with an exception for public cookbooks](../product/cooking/recipes/cookbooks-organizers/query-filters.md#lastmade-and-rating-in-recipe-filters-depend-on-who-asks).

Not promised: adding a timeline event through the API moves the date.

Verified by: integration test

### A recipe's own rating is the average of its users' ratings

Between: comments-ratings-sharing -> recipes, query-filters

Nothing else writes it: a rating sent with a recipe change does not replace the average, and one that comes with a new recipe counts as its creator's.
Filters and sorting by rating take the signed-in user's own rating first.

Not promised: the average is current [after a user was deleted](../product/cooking/recipes/comments-ratings-sharing/general.md#averages-are-not-recalculated-on-user-deletion).

Verified by: integration test

### The daily recipe history takes that day's planned recipes

Between: meal-plan -> comments-ratings-sharing, recipes

Once a day, day entries of today with a recipe become timeline events in the name of the entry's user, and move the last-made date of that user's household forward, never back.
A recipe already made today gets nothing more.

Not promised: meals added after the run, week entries, or days on which the server was down at that time are recorded.

Verified by: unit test

### Scheduled webhooks get the household's day entries

Between: meal-plan -> households

A due webhook receives the entries its household has at the time of sending, dated from the day of the previous check to today, both in UTC.
Week entries are left out, and without entries nothing is sent.

Not promised: a send that was missed or failed is made up.

Verified by: integration test

### An announcement goes to the household the thing belongs to

Between: all -> households

A recipe's events and timeline changes made through the API go to the notifiers of the recipe's household, whoever acted.
Those of cookbooks, shopping lists and planned meals go to their own household, and the daily recipe history's to the household whose plan it read.
Those of categories, tags and labels go to every household of the group.
Only notifiers get these events, not webhooks.

Not promised: every change is announced.
Tools, foods, units, comments, ratings, share links, merges, picture and file changes and bulk deletion of recipes are not.

Verified by: integration test

### Announcing never fails what was done

Between: households -> recipes, meal-plan, shopping-lists, cookbooks-organizers

Notifications about a person's request [are sent after the answer](../product/cooking/households/webhooks-notifiers-actions.md#event-notifications-never-fail-the-action).
A part may announce without handling a failed delivery.

Not promised: a notification arrives.

Verified by: integration test

### A new recipe takes its household's defaults once

Between: households -> recipes, importing

The [household's recipe defaults](../product/cooking/households/preferences-and-profile.md#new-recipes-take-the-households-recipe-defaults) are copied into a recipe when it is made.
Changing them later changes no existing recipe, unlike the household's privacy and recipe lock, which count at once.

Not promised: a recipe change that leaves settings out [falls back to these defaults](../product/cooking/recipes/recipe-basics/writing-and-deleting.md#missing-settings-fall-back-to-open-defaults).

Verified by: integration test

### A household with users cannot be deleted

Between: administration -> recipes, meal-plan, shopping-lists

Deleting it is refused with 400, so no recipe, planned meal or list is lost with a household.
Without users it goes with its preferences, feed address, cookbooks, webhooks, notifiers, recipe actions, invitations, on-hand marks and last-made dates.

Not promised: what happens to its meal plan rules.

Verified by: integration test

### A backup brings back what every part has stored

Between: administration -> all

A restore brings back every database table and each folder of the data directory that the backup holds, and the installation's secret.
A part that stores its data there needs nothing of its own for this.

Not promised: zip files, also those attached to recipes, and logs are kept.
Of the files lying directly in the data directory, only the secret comes back.

Verified by: unit test

### Accounts made without a household go to the configured default names

Between: administration -> users

LDAP, OIDC and reverse proxy sign-up, and an administrator who names none, put a new account into the group and household that have the configured default names.

Not promised: this still works after either was renamed, as then no account is made.

Verified by: integration test
