# Webhooks and notifiers

## Rules

### A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

### Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

### Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

### A test says whether it arrived

Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
An empty answer left people guessing whether their address was wrong.

### Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

### Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
Running an action from a recipe's menu needs no permission there.

### A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

### New integrations start enabled

A webhook or notifier created in the web app is enabled from the start.

### A host name with an internal address is refused

A host name is refused if any address it resolves to is internal and not allowed.

### Integrations

Webhooks, notifications and recipe actions, which send data of a household to addresses that people enter.

#### Webhooks and recipe actions do not reach local addresses unless allowed

Requests that the server sends to an address entered for a webhook or a recipe action do not go to local, private or otherwise internal targets, unless the server admin allows the host with HTTP_ALLOW_LIST.
A host in HTTP_DISALLOW_LIST is refused, even when it is also allowed.

#### A household keeps webhooks

Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time.
A time given with a time zone is kept as the UTC time of day.

#### A webhook is due once its daily time has passed

The server checks every minute.
An enabled webhook is due when its UTC time of day lies after the previous check and not after this one, also when that span crosses midnight.
A disabled webhook is never sent on schedule.

#### Testing a webhook and re-running today's

A household manager can send a test message to one webhook at once.
Re-running sends the household's enabled webhooks whose time today (UTC) has already passed again.

#### A household keeps notifiers whose address is never shown

Under /api/households/events/notifications household managers keep notifiers: a name, an Apprise address, whether enabled, and the events to be told about.
A new notifier is enabled with no event chosen.
The address is never returned; a change without an address keeps the stored one.
A change cannot move a notifier to another household.

#### A server admin can limit which notification services are used

When APPRISE_ALLOWED_SCHEMAS is set, saving a notifier with another kind of address answers 400, and notifiers saved earlier with one are skipped when sending.
Empty allows every kind.

- HTTP_ALLOW_LIST and HTTP_DISALLOW_LIST do not apply to notifiers; this setting is what limits them.

#### An event notifies the household's subscribed notifiers

When something happens, each enabled notifier of the household concerned that chose this kind of event is sent a message.
Changes to what the whole group shares, such as tags, categories and labels, concern every household of the group.
Addresses of the kinds form, json and xml, plain or secured, also get the event's data.

#### Testing a notifier

A household manager sends a test message to one notifier, whether or not it is enabled and whatever events it chose.
An unknown notifier answers 404.

#### A household keeps recipe actions

Under /api/households/recipe-actions a household keeps actions on recipes: a title, a kind (link or post) and an address, which must be http or https.
Every member reads them; adding, changing and removing needs the organize permission.
Another group does not see them.

#### Triggering a post action sends the recipe to its address

A member triggers a post action for a recipe of the group with a scale: the answer is 202, and the action, the recipe and the scale are then posted to the action's address.
A link action cannot be triggered (400).
An unknown action or recipe answers 404.
A blocked or unresolvable address answers 400 and nothing is sent.

### Webhook calls and delivery

Storing a household's webhooks and sending them on schedule or by hand.

#### Defaults of a new webhook

A webhook created with only a time is enabled, has an empty name and address, and the type mealplan, the only type there is.
The time is required.

#### A time without a zone is taken as UTC

A scheduled time given as a plain time of day is stored as that UTC time.
A value that is neither a time nor a date with time is refused with 422.

#### A webhook address is not checked when saved

Any text, also an empty one or a local address, can be saved as a webhook address; blocked or broken targets show only when the webhook is sent.

#### What a webhook receives

The POSTed JSON has message (title and body), eventType as a number (2 scheduled, 1 test), integrationId, eventId, timestamp and documentData with documentType, operation, webhookStartDt, webhookEndDt and webhookBody.
For a scheduled send the body holds the planned entries.

#### A webhook test sends an empty body in the background

POST /api/households/webhooks/{id}/test answers 200 at once and then sends the title Test Message, body text Test Webhook and an empty webhookBody, also when the webhook is disabled.
The caller does not learn whether it arrived.

#### Planned days for webhooks are UTC dates

A scheduled send picks the day entries dated from the UTC date of the previous check to the current UTC date, so away from UTC the day can differ from the one shown as today.

#### Webhooks missed while the server was down are not made up

The first check looks back only to the server's start, so a webhook whose time passed during downtime waits until the next day.

#### An error answer from the receiver is ignored

A receiver that answers with an error status counts as sent: nothing is retried, stored or reported.

#### One unreachable webhook stops the rest of the run

A blocked address, a refused connection or a timeout ends the whole scheduled run: the webhooks after it, also those of other households and groups, are not sent, and the next run does not catch them up.

#### Re-running sends within the request

POST /api/households/webhooks/rerun sends before it answers 200, so it takes as long as the receivers do, and a receiver that cannot be reached makes the call fail.

#### Re-running can make other households miss a webhook

A re-run also moves the server-wide mark of the last check to now.
A webhook of any household that fell due between the last scheduled check and the re-run is then not sent that day.

#### Re-running starts at server midnight and skips 00:00

The re-run window starts after midnight of the current UTC date read in the server's local time, so on a server not set to UTC it is shifted; on a UTC server a webhook timed exactly 00:00 is not sent again.

### Notifier calls and notification delivery

Storing a household's Apprise notifiers and sending event messages to them.

#### A notifier without an address is refused with 409

Creating a notifier needs a name; leaving out the address is not caught as a validation error but answers 409.

#### Creating a notifier takes only name and address

Events and the enabled switch sent along when creating are ignored; they are set with a later change.

#### Changing a notifier without events switches them off

A change must send id, group, household and name.
If it leaves out the event choices they are all turned off, and if it leaves out enabled the notifier is enabled.

#### Some event choices never send anything

Data migrations, data export and data import can be chosen, but nothing raises these events.
The test and webhook entries among the choices are not stored and read as off.

#### A sign-up notifies the joined household

The user signup event is raised only by registration, not when an administrator creates a user, and goes to the notifiers of the household joined; its data holds the username and e-mail address.

#### The notification title names the event

The title is the event's name, in the language of the request that caused it; a message with no text of its own carries the word generic as body.

#### Which data custom addresses get

For form, json and xml addresses the message carries event_type, integration_id, document_data as JSON text, event_id and timestamp, added to the address as parameters and merged with those already there.

#### A test notification carries no event data

A notifier test sends the title Test Message and a fixed sentence in the requester's language to the stored address as it is, without the extra data fields that real events add for custom addresses.

#### A notifier test does not report failure

The test answers 204 whether or not the message could be delivered, also when the address's kind is no longer allowed and nothing is sent.

#### Events say which integration caused them

An event caused with a token that carries an integration id passes that id on; otherwise it is generic.
Scheduled webhooks use mealie_generic_user.

### Recipe action calls and triggering

Storing a household's recipe actions and running them for a recipe.

#### A recipe action needs a kind, title and address

The kind must be link or post and the address must start with http:// or https://, in any letter case; anything else is refused with 422.

#### Changing a recipe action requires the scope ids

Unlike creating, changing an action needs groupId and householdId in the body besides kind, title and address, although their values are not used.

#### The trigger scale

The trigger body takes recipe_scale, default 1, with no lower or upper limit.
The recipe is sent as stored, with the scale beside it and no amounts recalculated.

#### What a post action receives

The posted JSON has action, content (the full recipe) and recipe_scale, with field names in snake_case, unlike the camelCase of the API and of webhooks.

#### The result of a triggered action is not reported

After the 202 the receiver's answer is ignored; a timeout or error status reaches nobody who triggered it, and nothing is retried.

### Webhooks page

A list of the household's webhooks as expandable panels, each with an editor.
The page's text says they run when a meal is planned for the day.

#### Create adds a ready-made webhook

The create button saves a new webhook at once, without a dialog: named New Webhook, enabled, without address, at 00:00 UTC.

#### Panel headings

Each panel's heading shows the saved name and the daily time in the viewer's local time; its icon is highlighted when the webhook is enabled.

#### Times are local on screen

The time is entered in the viewer's local time and converted to UTC when saved.

#### Webhooks are deleted without asking

Delete in a webhook's editor removes it at once, with no confirmation.

#### Testing sends the saved webhook

Test uses the webhook as saved, not unsaved edits, and then shows Test Message Sent without looking at whether it worked.

### Notifiers page

A list of the household's notifiers as expandable panels, with links to the Apprise documentation and to its pages on several services.

#### New notification dialog

Creating asks in a dialog for a name and an Apprise address only; the notifier is saved enabled.
The fields keep what was typed when the dialog is opened again.

#### Choosing events

An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
All have create, update and delete, except users, which has only a new user joining.

#### Address field starts empty

The address field of a saved notifier is empty, and its hint says this is intentional.
Saving with it blank keeps the stored address.

#### Deleting a notifier is confirmed

Delete opens a confirmation dialog, and the notifier is removed only on confirming.

#### Saving one reloads all

Saving, creating or deleting a notifier fetches the whole list again, so unsaved edits in other notifiers are lost.

#### Testing gives no answer on screen

Test sends a test message through the saved notifier; the page shows no message about success or failure.

### Recipe actions in the web app

Recipe actions are managed as a table under data management and run from a recipe's menu.

#### The actions table

The table shows title, address and type, sorted by title, 15 rows to a page, with a search field.
Columns can be hidden, and Download saves all actions as export.json.

#### Creating and editing an action

The dialog asks for title, address and type, Link or Post, and can't be confirmed until all are filled and the address is a valid web address.

#### Deleting actions is confirmed

Deleting one action asks for confirmation and names it.
Selected actions can be deleted together after a confirmation that lists them.

#### Actions in the recipe menu

The household's actions appear below the other entries of a recipe's menu, ordered by title.
They are fetched once and remembered until sign-out; one created since then is added at the end.

#### A link action opens a new tab

The address opens in a new tab with its first ${url}, ${id}, ${slug}, ${servings}, ${yieldQuantity} and ${yieldText} replaced.
Servings and yield are multiplied by the chosen scale, a missing number counting as 1.

#### Share links inside an action address

Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds.
If a link can't be made, the tab closes and an error is shown.

#### A post action reports back

Running a post action has the server send the recipe, with its current scale, and shows Message Sent or Something Went Wrong!.
A link action shows no such message.
