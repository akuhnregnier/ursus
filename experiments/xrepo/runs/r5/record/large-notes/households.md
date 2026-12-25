# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.

Applies to: Cookbooks and organizers.

## A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.

Applies to: Cookbooks and organizers, What people add to recipes, and share links, Shopping lists.

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.

## An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.

## A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

Applies to: Webhook calls and delivery, Notifier calls and notification delivery, Recipe action calls and triggering, Meal plan rule calls, Member list and permission calls.

## A bad list query is refused

These paged lists accept a query filter and an order. A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

Applies to: Webhook calls and delivery, Notifier calls and notification delivery, Recipe action calls and triggering, Meal plan rule calls, Member list and permission calls.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

Applies to: Webhook calls and delivery, Notifier calls and notification delivery, Recipe action calls and triggering, Meal plan rule calls.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value. A notifier's address is the exception and is kept.

Applies to: Webhook calls and delivery, Notifier calls and notification delivery, Meal plan rule calls, The household's own profile and settings.

## Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

Applies to: The household's own profile and settings, Recipe action calls and triggering, Meal plan rule calls.

## Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout. Redirects are followed, and every hop is checked against the blocked and allowed targets again.

Applies to: Webhook calls and delivery, Recipe action calls and triggering.

## Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

Applies to: Notifier calls and notification delivery.

## A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing. Households were left with nobody who could give permissions back.

## A preference that is left out stays as it was

Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default. A household became private again because an app didn't send the field.

## A new preference changes nothing for existing households

A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before. People disliked finding that an update had changed how their kitchen works.

## Statistics say whose things they count

A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup. Families took the group's numbers for their own.

## A test says whether it arrived

Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null. An empty answer left people guessing whether their address was wrong.

## A meal plan rule tells how many recipes it leaves

Every new call that saves a meal plan rule answers with matchingRecipes, the number of recipes that satisfy that rule at that moment, and saves it also when the number is 0. People found out only days later that their rule matched nothing.

Applies to: Meal plan.

## Weeks start on the household's first day

Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale. A week that began on the wrong day split the weekend's cooking.

Applies to: Meal plan.

## Only a successful registration uses up an invitation

In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was. A typo in the sign-up form cost people their only invitation.

Applies to: Users and signing in.

## Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them. A moved member could suddenly manage people they had just met.

Applies to: Administration and scheduled tasks.

## Sending out never holds up or undoes an action

Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.

Applies to: the whole product.

## A stored secret is written, not read back

Every field added from now on that holds a password, key or token for another service is never returned, only whether it is set, as a boolean; a change that leaves it out keeps the stored one. Keys showed up in screenshots that people posted when asking for help.

Applies to: the whole product.

## A refusal names the missing permission

A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.

Applies to: the whole product.

## A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.

Applies to: Recipes, Cookbooks and organizers, Shopping lists.

## Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

Applies to: Household settings page, Webhooks page, Notifiers page.

## Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

Applies to: Webhooks page, Notifiers page.

## The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

Applies to: Profile page: the way into the household.

## Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission. Running an action from a recipe's menu needs no permission there.

Applies to: Recipe actions in the web app.

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed. Member permissions are the exception and save on the click.

Applies to: Household settings page, Webhooks page, Notifiers page, Meal plan rules page, Members page.

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message. Only the household preferences report the result of saving.

Applies to: Webhooks page, Notifiers page, Meal plan rules page, Recipe actions in the web app, Members page.

## Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

Applies to: Household settings page, Recipe actions in the web app.

## A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

Applies to: Webhooks page, Notifiers page.

## New integrations start enabled

A webhook or notifier created in the web app is enabled from the start.

Applies to: Webhooks page, Notifiers page.

## Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

Applies to: Webhooks page, Notifiers page, Meal plan rules page, Recipe actions in the web app.

## A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

Applies to: Webhook calls and delivery, Notifier calls and notification delivery, Recipe action calls and triggering, Meal plan rule calls.

## The checked address is the one connected to

A host name is refused if any address it resolves to is internal and not allowed, and the request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.

Applies to: Webhook calls and delivery, Recipe action calls and triggering.

## A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

Applies to: Notifier calls and notification delivery, Webhook calls and delivery.

## A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

Applies to: Recipe action calls and triggering.

## Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

Applies to: Household settings page.

## The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

Applies to: Recipe actions in the web app.

## Sharing waits for what decides visibility

Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.

Why: A share link must not be chosen only because something had not loaded yet.

Applies to: Household settings page.

## Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household. A household that still has users cannot be deleted.

## Household and preferences

What a household is set to, and what its preferences change.

### A member reads their household

Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.

Follows: Household: a part of a group with its own members and preferences.

### A household manager changes the preferences

A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.

Follows: Household: a part of a group with its own members and preferences.

### A new household starts from the privacy of its group or registration

A household created without preferences is private, and its recipes are not public, when its group is private. A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.

Follows: Household: a part of a group with its own members and preferences.

### A private household is not shown to the public

Anonymous visitors of a group see only households that are not private; a private household answers 404 there. Members of the group still read its recipes.

Follows: Household: a part of a group with its own members and preferences.

### A household can lock its recipes against edits from other households

While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes. Without the lock they can change it, unless the recipe itself is locked.

Follows: Household: a part of a group with its own members and preferences.

### New recipes take the household's recipe defaults

A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled. A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.

Follows: Household: a part of a group with its own members and preferences.

## Members and permissions

Who belongs to a household and what each member may do.

### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize. In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions. Without the permission the answer is 403 with a message. Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.

### Listing the members of a household

GET /api/households/members lists the users of the requester's household and no others, to members with the manage permission.

Follows: Household: a part of a group with its own members and preferences.

### Setting another member's permissions

PUT /api/households/permissions sets all four permissions of another member of the requester's household; a permission left out is taken away. A user of another household, or oneself, is refused with 403; an unknown user answers 404.

Follows: Household: a part of a group with its own members and preferences.

## Invitations

Bringing new people into a household.

### Invitation: a token that lets people join one household

An invitation is a secret token that belongs to one household of a group and can be used a set number of times.

### Creating an invitation

A member with the invite permission creates an invitation with a number of uses, for their own household. Only an admin may create one for another household or group; others get 403. While password login is not allowed, no invitation is created.

Follows: Invitation: a token that lets people join one household.

### Only admins list invitations

GET /api/households/invitations gives an admin the open invitations of their own household; anyone else gets 403.

Follows: Invitation: a token that lets people join one household.

### Mailing an invitation link

A member with the invite permission has a registration link with a given token mailed to an address. The answer says whether sending worked. While password login is not allowed, the request is refused.

Follows: Invitation: a token that lets people join one household.

### Registering with an invitation joins its household

Somebody who registers with an invitation token joins the token's group and household with none of the four permissions, also while sign-up is disabled. Each registration uses the token once; after the last use it is gone. An unknown token answers 400.

Follows: Invitation: a token that lets people join one household.

## Integrations

Webhooks, notifications and recipe actions, which send data of a household to addresses that people enter.

### Webhooks and recipe actions do not reach local addresses unless allowed

Requests that the server sends to an address entered for a webhook or a recipe action do not go to local, private or otherwise internal targets, unless the server admin allows the host with HTTP_ALLOW_LIST. A host in HTTP_DISALLOW_LIST is refused, even when it is also allowed.

Applies to: A household keeps webhooks, A webhook is due once its daily time has passed, Testing a webhook and re-running today's, A household keeps recipe actions, Triggering a post action sends the recipe to its address.

### A household keeps webhooks

Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time. A time given with a time zone is kept as the UTC time of day.

### A webhook is due once its daily time has passed

The server checks every minute. An enabled webhook is due when its UTC time of day lies after the previous check and not after this one, also when that span crosses midnight. A disabled webhook is never sent on schedule.

Builds on: A household keeps webhooks, Webhooks send the planned meals.

### Testing a webhook and re-running today's

A household manager can send a test message to one webhook at once. Re-running sends the household's enabled webhooks whose time today (UTC) has already passed again.

Builds on: A household keeps webhooks.

### A household keeps notifiers whose address is never shown

Under /api/households/events/notifications household managers keep notifiers: a name, an Apprise address, whether enabled, and the events to be told about. A new notifier is enabled with no event chosen. The address is never returned; a change without an address keeps the stored one. A change cannot move a notifier to another household.

### A server admin can limit which notification services are used

When APPRISE_ALLOWED_SCHEMAS is set, saving a notifier with another kind of address answers 400, and notifiers saved earlier with one are skipped when sending. Empty allows every kind.

- HTTP_ALLOW_LIST and HTTP_DISALLOW_LIST do not apply to notifiers; this setting is what limits them.

Builds on: A household keeps notifiers whose address is never shown.

### An event notifies the household's subscribed notifiers

When something happens, each enabled notifier of the household concerned that chose this kind of event is sent a message. Changes to what the whole group shares, such as tags, categories and labels, concern every household of the group. Addresses of the kinds form, json and xml, plain or secured, also get the event's data.

Builds on: A household keeps notifiers whose address is never shown.

### Testing a notifier

A household manager sends a test message to one notifier, whether or not it is enabled and whatever events it chose. An unknown notifier answers 404.

Builds on: A household keeps notifiers whose address is never shown.

### A household keeps recipe actions

Under /api/households/recipe-actions a household keeps actions on recipes: a title, a kind (link or post) and an address, which must be http or https. Every member reads them; adding, changing and removing needs the organize permission. Another group does not see them.

### Triggering a post action sends the recipe to its address

A member triggers a post action for a recipe of the group with a scale: the answer is 202, and the action, the recipe and the scale are then posted to the action's address. A link action cannot be triggered (400). An unknown action or recipe answers 404. A blocked or unresolvable address answers 400 and nothing is sent.

Builds on: A household keeps recipe actions.

## Household statistics count the household's recipes and members

GET /api/households/statistics gives any member the number of recipes and users of the household, and the number of categories, tags and tools of the whole group.

Follows: Household: a part of a group with its own members and preferences.

## Each household has its own last-made date of a recipe

GET /api/households/self/recipes/{slug} gives the household's data for any recipe of the group: when the household last made it, or nothing. An unknown recipe answers 404. What one household records does not change another's.

Follows: Household: a part of a group with its own members and preferences.

## The household's own profile and settings

The calls with which members read their household and its recipe data, and replace its preferences.

### The household read shows webhook addresses to every member

The answer of /api/households/self includes each webhook with its address, name, time and whether it is enabled, even for members without the manage household permission who are refused on the webhook calls.

### The household read names members only by id and full name

In /api/households/self each member appears with id and full name only, and the group is given as its name.

### Preference fields left out revert to defaults

Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off. An empty body therefore makes the household private.

Builds on: A change replaces the whole object.

### The first day of the week is not range checked

The preference firstDayOfWeek is stored as any whole number; values outside a week are not refused.

### Household recipe data can be asked by id or slug

GET /api/households/self/recipes/{slug} also accepts the recipe's id. The answer holds the recipe id and lastMade, and reading it stores nothing when the household has no data for the recipe.

### A taken household name gets a number

Creating a household with a name already used in the group does not fail: it is saved as "Name (1)", "Name (2)" and so on, giving up after ten attempts.

### Deleting a household removes its integrations

Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.

## Member list and permission calls

The calls that list a household's members and set what each of them may do.

### The member list can be narrowed but not widened

A query filter on GET /api/households/members is combined with the restriction to the requester's household, so it never shows users of another one.

### Setting permissions answers with the updated member

PUT /api/households/permissions needs the target's userId, changes only the four household permissions, not administrator status, and returns the user as saved.

### Administrators get no shortcut on member permissions

PUT /api/households/permissions refuses a user of another group or household with 403 even when the requester is an administrator, and the call itself needs the requester's manage permission.

## Invitation calls and token life

How invitation tokens are made, listed, mailed and used up.

### A new invitation answers with its token

Creating an invitation answers 201 with the random token, the uses left, and the group and household, which default to the requester's. The number of uses is required.

### Zero or negative uses never run out

The number of uses is not checked. A token created with 0 or fewer uses is accepted at registration again and again, because it is removed only when its count reaches exactly 0, so only the age clean-up ends it.

### An invitation cannot be withdrawn

The invitation calls only list, create and mail; there is none to change or delete a token. It ends by being used up or by the clean-up of old invitations.

### The mailed link and language

The mailed link is the server's BASE_URL followed by /register?token= and the token given. The mail's language follows the request's Accept-Language header.

### The mailed token and address are not checked

Mailing an invitation does not verify that the token exists or belongs to the requester's household, nor the form of the address; it sends the link as given.

### A mail that is not sent still answers 200

The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.

## Webhook calls and delivery

Storing a household's webhooks and sending them on schedule or by hand.

### Defaults of a new webhook

A webhook created with only a time is enabled, has an empty name and address, and the type mealplan, the only type there is. The time is required.

### A time without a zone is taken as UTC

A scheduled time given as a plain time of day is stored as that UTC time. A value that is neither a time nor a date with time is refused with 422.

### A webhook address is not checked when saved

Any text, also an empty one or a local address, can be saved as a webhook address; blocked or broken targets show only when the webhook is sent.

### What a webhook receives

The POSTed JSON has message (title and body), eventType as a number (2 scheduled, 1 test), integrationId, eventId, timestamp and documentData with documentType, operation, webhookStartDt, webhookEndDt and webhookBody. For a scheduled send the body holds the planned entries.

### A webhook test sends an empty body in the background

POST /api/households/webhooks/{id}/test answers 200 at once and then sends the title Test Message, body text Test Webhook and an empty webhookBody, also when the webhook is disabled. The caller does not learn whether it arrived.

### Planned days for webhooks are UTC dates

A scheduled send picks the day entries dated from the UTC date of the previous check to the current UTC date, so away from UTC the day can differ from the one shown as today.

### Webhooks missed while the server was down are not made up

The first check looks back only to the server's start, so a webhook whose time passed during downtime waits until the next day.

### An error answer from the receiver is ignored

A receiver that answers with an error status counts as sent: nothing is retried, stored or reported.

### One unreachable webhook stops the rest of the run

A blocked address, a refused connection or a timeout ends the whole scheduled run: the webhooks after it, also those of other households and groups, are not sent, and the next run does not catch them up.

### Re-running sends within the request

POST /api/households/webhooks/rerun sends before it answers 200, so it takes as long as the receivers do, and a receiver that cannot be reached makes the call fail.

### Re-running can make other households miss a webhook

A re-run also moves the server-wide mark of the last check to now. A webhook of any household that fell due between the last scheduled check and the re-run is then not sent that day.

### Re-running starts at server midnight and skips 00:00

The re-run window starts after midnight of the current UTC date read in the server's local time, so on a server not set to UTC it is shifted; on a UTC server a webhook timed exactly 00:00 is not sent again.

## Notifier calls and notification delivery

Storing a household's Apprise notifiers and sending event messages to them.

### A notifier without an address is refused with 409

Creating a notifier needs a name; leaving out the address is not caught as a validation error but answers 409.

### Creating a notifier takes only name and address

Events and the enabled switch sent along when creating are ignored; they are set with a later change.

### Changing a notifier without events switches them off

A change must send id, group, household and name. If it leaves out the event choices they are all turned off, and if it leaves out enabled the notifier is enabled.

Builds on: A change replaces the whole object.

### Some event choices never send anything

Data migrations, data export and data import can be chosen, but nothing raises these events. The test and webhook entries among the choices are not stored and read as off.

### A sign-up notifies the joined household

The user signup event is raised only by registration, not when an administrator creates a user, and goes to the notifiers of the household joined; its data holds the username and e-mail address.

### The notification title names the event

The title is the event's name, in the language of the request that caused it; a message with no text of its own carries the word generic as body.

### Which data custom addresses get

For form, json and xml addresses the message carries event_type, integration_id, document_data as JSON text, event_id and timestamp, added to the address as parameters and merged with those already there.

### A test notification carries no event data

A notifier test sends the title Test Message and a fixed sentence in the requester's language to the stored address as it is, without the extra data fields that real events add for custom addresses.

### A notifier test does not report failure

The test answers 204 whether or not the message could be delivered, also when the address's kind is no longer allowed and nothing is sent.

### Events say which integration caused them

An event caused with a token that carries an integration id passes that id on; otherwise it is generic. Scheduled webhooks use mealie_generic_user.

## Recipe action calls and triggering

Storing a household's recipe actions and running them for a recipe.

### A recipe action needs a kind, title and address

The kind must be link or post and the address must start with http:// or https://, in any letter case; anything else is refused with 422.

### Changing a recipe action requires the scope ids

Unlike creating, changing an action needs groupId and householdId in the body besides kind, title and address, although their values are not used.

Builds on: A change never moves an item to another household.

### The trigger scale

The trigger body takes recipe_scale, default 1, with no lower or upper limit. The recipe is sent as stored, with the scale beside it and no amounts recalculated.

### What a post action receives

The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.

### The result of a triggered action is not reported

After the 202 the receiver's answer is ignored; a timeout or error status reaches nobody who triggered it, and nothing is retried.

## Meal plan rule calls

Storing and reading the rules that limit which recipes are picked at random for the plan.

### An empty rule limits nothing

A rule created with an empty body applies to all days and all meal types and has an empty filter. Days and meal types outside the fixed lists are refused with 422.

### Any member can change or remove rules

Adding, changing and removing meal plan rules currently check no permission, so every member of the household can do all three.

### A rule is returned with its filter parsed

A rule carries the filter text and its parsed parts. A stored filter that can no longer be parsed is logged and returned with empty parts instead of failing the request.

### Rules limit only random picks

Meal plan rules are applied when a random entry is made; entries that people add or change with a recipe of their choice are not checked against them.

## Profile page: the way into the household

The profile page shows the household's statistics, a button for an invitation link and cards that lead to the household's and group's management pages. Which of them appear depends on the member's permissions and on whether advanced features are on.

### Statistics cards

The profile page shows counts of recipes, users, categories, tags and tools as cards. Each card is a link to the matching list; the users card leads to the members page.

### User count hidden without manage

A member without the manage permission sees no card with the number of users.

Builds on: Statistics cards.

### Invitation button on the profile

The button for an invitation link appears only for members with the invite permission, and is hidden for everybody while password login is not allowed.

Builds on: Inviting from the web app.

## Household settings page

One page where the household's preferences are edited: privacy, recipe locking, announcements, first day of the week and the defaults for new recipes. The household's name can't be changed there.

### Changes take effect on Update

Ticking a box or choosing a day sends nothing by itself. The Update button saves all preferences at once, and a message says that the settings were updated or that the update failed.

### Private household explained

The private household box is described as turning off all public view options and overriding the individual public settings; a link leads to the documentation's explanation. The box for showing recipes outside the group stays usable while it is ticked.

### Admins are not held by the recipe lock

An information icon beside the recipe lock setting says that site administrators can always edit or delete recipes of any household.

### First day of the week

The household chooses any weekday as first day of the week, Sunday if none is set. The meal planner's weeks and the date pickers for planning, last made, share expiry and date filters start on it.

### Household switches comments off

While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says. Otherwise the recipe's own setting decides.

### Announcements need three yeses

A member gets Mealie's announcements only while the member, the household and the group all have announcements switched on.

### Editing recipes of a locking household

The web app offers no editing of another household's recipe while that household locks its recipes, or while its preferences aren't known. The recipe's creator and admins of the group can still edit.

### Share gives a plain link for public recipes

Share hands out the recipe's ordinary link when the group is not private, the recipe's own household is not private and the recipe is public. Otherwise it opens the dialog for share links.

## Members page

A table of the household's members where their permissions are set. A link on it leads to editing one's own profile.

### Columns and sorting

The table shows avatar, username, full name, whether the user is Admin or User, and boxes for manage, organize, invite and manage household. Username, full name and the admin column can be sorted; all members are on one page.

### Permissions are explained

The page's introduction describes the permissions, and each of the four permission columns has an information icon with a tooltip.

### Own and admin rows are disabled

The permission boxes are disabled in one's own row and in the rows of admins.

### A tick is saved at once

Ticking or unticking a box immediately sends all four of that member's permissions; there is no save button. No message confirms it or reports a refusal, and the box stays as clicked.

### The page itself needs only sign-in

Any signed-in user can open the members page by its address. Without the manage permission the list can't be fetched and no members are shown.

### Announcements point to the members page

Announcements about changed permissions give members with the manage permission a button to the members page. Others who lack the permission in question are told to ask a group manager or the server admin.

## Inviting from the web app

A dialog that shows a registration link for a new person and can mail it. Users with the invite permission open it from the profile page, and it is also offered in the admin's user management.

### A one-use link on opening

For a member who is not an admin, each opening of the dialog creates a new invitation with one use and shows its registration link, read-only with a copy button.

### Admins choose group and household

An admin first chooses a group and then one of that group's households; the link is created once the household is chosen.

### The invite button needs an email address

The button that mails the link stays disabled until a valid email address is entered. Pressing Enter in the field sends without that check.

### Mailing without a chosen household

If an admin mails an invitation before a household is chosen, a one-use invitation for the admin's own household is created and sent.

Builds on: Admins choose group and household.

### Dialog closes after sending

After mailing, a message says Email Sent or Error Sending Email and the dialog closes in both cases.

### The link skips to the account details

Opening a registration link with a token goes straight to entering the account details for joining, without asking for the token. Choosing to create a new group instead drops the token.

## Webhooks page

A list of the household's webhooks as expandable panels, each with an editor. The page's text says they run when a meal is planned for the day.

### Create adds a ready-made webhook

The create button saves a new webhook at once, without a dialog: named New Webhook, enabled, without address, at 00:00 UTC.

### Panel headings

Each panel's heading shows the saved name and the daily time in the viewer's local time; its icon is highlighted when the webhook is enabled.

### Times are local on screen

The time is entered in the viewer's local time and converted to UTC when saved.

### Webhooks are deleted without asking

Delete in a webhook's editor removes it at once, with no confirmation.

### Testing sends the saved webhook

Test uses the webhook as saved, not unsaved edits, and then shows Test Message Sent without looking at whether it worked.

## Notifiers page

A list of the household's notifiers as expandable panels, with links to the Apprise documentation and to its pages on several services.

### New notification dialog

Creating asks in a dialog for a name and an Apprise address only; the notifier is saved enabled. The fields keep what was typed when the dialog is opened again.

### Choosing events

An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels. All have create, update and delete, except users, which has only a new user joining.

### Address field starts empty

The address field of a saved notifier is empty, and its hint says this is intentional. Saving with it blank keeps the stored address.

### Deleting a notifier is confirmed

Delete opens a confirmation dialog, and the notifier is removed only on confirming.

### Saving one reloads all

Saving, creating or deleting a notifier fetches the whole list again, so unsaved edits in other notifiers are lost.

### Testing gives no answer on screen

Test sends a test message through the saved notifier; the page shows no message about success or failure.

## Recipe actions in the web app

Recipe actions are managed as a table under data management and run from a recipe's menu.

### The actions table

The table shows title, address and type, sorted by title, 15 rows to a page, with a search field. Columns can be hidden, and Download saves all actions as export.json.

### Creating and editing an action

The dialog asks for title, address and type, Link or Post, and can't be confirmed until all are filled and the address is a valid web address.

### Deleting actions is confirmed

Deleting one action asks for confirmation and names it. Selected actions can be deleted together after a confirmation that lists them.

### Actions in the recipe menu

The household's actions appear below the other entries of a recipe's menu, ordered by title. They are fetched once and remembered until sign-out; one created since then is added at the end.

### A link action opens a new tab

The address opens in a new tab with its first ${url}, ${id}, ${slug}, ${servings}, ${yieldQuantity} and ${yieldText} replaced. Servings and yield are multiplied by the chosen scale, a missing number counting as 1.

### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds. If a link can't be made, the tab closes and an error is shown.

Builds on: A link action opens a new tab.

### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!. A link action shows no such message.

## Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content. After a rule is created the form is reset.

### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries. A sentence below the filter sums up which days and meal types the rule will apply to.

### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips. Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
