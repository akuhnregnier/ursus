# Household preferences

## Rules

### A preference that is left out stays as it was

Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
A household became private again because an app didn't send the field.

### A new preference changes nothing for existing households

A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
People disliked finding that an update had changed how their kitchen works.

### Statistics say whose things they count

A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
Families took the group's numbers for their own.

### Household and preferences

What a household is set to, and what its preferences change.

#### A member reads their household

Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.

#### A household manager changes the preferences

A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.

#### A new household starts from the privacy of its group or registration

A household created without preferences is private, and its recipes are not public, when its group is private.
A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.

#### A private household is not shown to the public

Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
Members of the group still read its recipes.

#### A household can lock its recipes against edits from other households

While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes.
Without the lock they can change it, unless the recipe itself is locked.

#### New recipes take the household's recipe defaults

A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.

### Household statistics count the household's recipes and members

GET /api/households/statistics gives any member the number of recipes and users of the household, and the number of categories, tags and tools of the whole group.

### Each household has its own last-made date of a recipe

GET /api/households/self/recipes/{slug} gives the household's data for any recipe of the group: when the household last made it, or nothing.
An unknown recipe answers 404.
What one household records does not change another's.

### The household's own profile and settings

The calls with which members read their household and its recipe data, and replace its preferences.

#### The household read shows webhook addresses to every member

The answer of /api/households/self includes each webhook with its address, name, time and whether it is enabled, even for members without the manage household permission who are refused on the webhook calls.

#### The household read names members only by id and full name

In /api/households/self each member appears with id and full name only, and the group is given as its name.

#### Preference fields left out revert to defaults

Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
An empty body therefore makes the household private.

#### The first day of the week is not range checked

The preference firstDayOfWeek is stored as any whole number; values outside a week are not refused.

#### Household recipe data can be asked by id or slug

GET /api/households/self/recipes/{slug} also accepts the recipe's id.
The answer holds the recipe id and lastMade, and reading it stores nothing when the household has no data for the recipe.

#### A taken household name gets a number

Creating a household with a name already used in the group does not fail: it is saved as "Name (1)", "Name (2)" and so on, giving up after ten attempts.

#### Deleting a household removes its integrations

Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.

### Profile page: the way into the household

The profile page shows the household's statistics, a button for an invitation link and cards that lead to the household's and group's management pages.
Which of them appear depends on the member's permissions and on whether advanced features are on.

#### Statistics cards

The profile page shows counts of recipes, users, categories, tags and tools as cards.
Each card is a link to the matching list; the users card leads to the members page.

#### User count hidden without manage

A member without the manage permission sees no card with the number of users.

#### Invitation button on the profile

The button for an invitation link appears only for members with the invite permission, and is hidden for everybody while password login is not allowed.

### Household settings page

One page where the household's preferences are edited: privacy, recipe locking, announcements, first day of the week and the defaults for new recipes.
The household's name can't be changed there.

#### Changes take effect on Update

Ticking a box or choosing a day sends nothing by itself.
The Update button saves all preferences at once, and a message says that the settings were updated or that the update failed.

#### Private household explained

The private household box is described as turning off all public view options and overriding the individual public settings; a link leads to the documentation's explanation.
The box for showing recipes outside the group stays usable while it is ticked.

#### Admins are not held by the recipe lock

An information icon beside the recipe lock setting says that site administrators can always edit or delete recipes of any household.

#### First day of the week

The household chooses any weekday as first day of the week, Sunday if none is set.
The meal planner's weeks and the date pickers for planning, last made, share expiry and date filters start on it.

#### Household switches comments off

While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
Otherwise the recipe's own setting decides.

#### Announcements need three yeses

A member gets Mealie's announcements only while the member, the household and the group all have announcements switched on.

#### Editing recipes of a locking household

The web app offers no editing of another household's recipe while that household locks its recipes, or while its preferences aren't known.
The recipe's creator and admins of the group can still edit.

#### Share gives a plain link for public recipes

Share hands out the recipe's ordinary link when the group is not private, the recipe's own household is not private and the recipe is public.
Otherwise it opens the dialog for share links.
