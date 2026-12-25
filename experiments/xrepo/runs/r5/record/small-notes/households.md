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
