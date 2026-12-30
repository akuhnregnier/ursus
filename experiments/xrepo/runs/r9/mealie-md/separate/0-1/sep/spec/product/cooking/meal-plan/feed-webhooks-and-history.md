# Plan feed and history

## Rules

### What acts on the plan

#### The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
A day entry whose type has a start time is timed; every other entry is an all-day event.

#### The feed is off until a household manager enables it

The feed address holds a secret token of the household.
There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
Members can read the token.
The household preferences neither show it nor clear it.

#### Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
Without entries nothing is sent.

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
A recipe already made today gets nothing more.

#### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it.
When a user is deleted, the entries they made are removed with them.

### Calendar feed in detail

The secret feed address returns an iCalendar file whose content and look are set by query parameters.

#### The feed is a calendar named after the household

The feed is served as text/calendar with the file name mealplan.ics and no-cache, named "Mealie - <household>".
It suggests that calendar apps refresh it every hour.

#### The feed has no upper date limit

The feed holds every entry dated from 90 days before today (UTC) onwards, however far ahead.
A week entry counts by its start date.

#### The feed can be narrowed by type and recipe

types, which may be repeated, limits the feed to those meal types; by default all appear. includeNotes=false leaves out entries without a recipe.

#### Timed events last an hour by default

A meal type given a start time, such as dinner=18:00, becomes a timed event lasting duration minutes, 60 by default and between 1 and 1440.
Other values answer 422.

#### Start times are read in the server's zone unless told otherwise

tz takes an IANA time zone name for the start times and is announced in the calendar; without it the server's zone is used.
An unknown name answers 422.

#### Titles and descriptions come from templates

summary and description are templates of up to 500 characters with ${field} placeholders; longer ones answer 422.
By default the title is the meal type and the recipe name or entry title, and the description the entry's text and the recipe link.

#### Placeholders without a value are empty

Unknown placeholders and missing values are replaced by nothing, and the blank lines this leaves are collapsed.
Recipe placeholders such as servings, times, tags or tools are filled only for entries with a recipe.

#### Servings in the feed are scaled

The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.

#### Events carry categories and a link and block no time

Each event is categorised with its meal type and the recipe's categories, links to the recipe if it has one, and is marked as not busy.

#### Edits reach subscribed calendars as updates

An event keeps the same identifier for as long as its entry exists.
Its modification time and sequence number follow the later of the entry's and the recipe's last change.

### Notifications about the plan

Creating, changing, deleting and copying entries raise events for the household's notifiers.

#### Notifications go out after the answer

Plan notifications are sent in the background after the call has answered, so a notifier that fails does not turn a successful change into an error.

#### Notification texts follow the requester's language

The title and message of a plan notification are written in the language of the request that changed the plan, not in a language of the recipient.
The meal type in the message is translated too.

#### Each kind of change is subscribed separately

A household's notifier has separate options for new, changed and deleted meal plan entries, all off by default.
Only enabled notifiers of that household receive them.

#### Custom notifier addresses receive entry data

Notifiers with json, xml or form addresses also receive the event type, entry number, date, end date and the recipe's id, name and slug.
For a copy they receive all new entry numbers and the first and last target day.

### Scheduled work on the plan

Webhooks and the recipe history read the plan in the background.

#### Webhooks fire on a five-minute check

A webhook is due when its scheduled time of day, held in UTC, falls after the previous check and no later than the current one, also across midnight.
Checks run every 5 minutes, so delivery can lag by about that much.

#### Missed webhook times are not caught up

The time of the previous check is kept only in memory.
Scheduled times that pass while the application is stopped are not sent after it starts again.

#### An unreachable webhook can stop the run

Each webhook is posted with a 15-second timeout and its response status is ignored.
A connection that fails or is blocked by the host lists ends that run, so webhooks not yet sent in it are skipped.

#### Webhooks of today can be fired again

A household manager can rerun the household's enabled webhooks scheduled between midnight and now.
This also resets the time of the last check for the whole server, so other households' webhooks that became due since the last check are skipped.

#### A webhook test sends no meals

Testing a webhook posts a test message with an empty body list right away in the background, whatever its scheduled time or enabled state.

#### History entries name the meal

The history entry says the user made this for breakfast, lunch, dinner and so on, or made it as a side, and is translated into each reader's language when shown.

#### A recipe planned twice today is recorded twice

If a recipe not yet made today is planned in several of today's entries, one run records a timeline event for each of them and sets the last-made date once.

#### Meals added after the daily run are not recorded

The recipe history looks only at the current day when its task runs.
An entry added for today afterwards, or for a day on which the application was not running at that time, never reaches the history.

#### Recording planned meals raises recipe updates

Each recorded timeline event and each moved last-made date raises a recipe-updated event for the household's notifiers.

### Subscribe to Calendar dialog

A dialog in the planner's overflow menu turns the calendar link on and off and builds the address to subscribe to.

#### The link carries only what differs from the defaults

The address always names the app language and adds the other choices only when they differ from the defaults; blank templates count as default, and the browser's time zone is added only when a start time is set.
It updates as the choices change.

Why: The feed applies the same defaults itself, and blank templates fall back to them.

#### Turning the link on and off

While the link is off, members who can manage the household see Turn On; others are told to ask such a member.
When it is on, only managers see Turn Off and Reset; a hint says that both stop existing subscriptions.

#### Choosing what the calendar shows

Anyone who opens the dialog can choose meal types (all at first), whether notes are included (yes at first), a start time per chosen type, the length in minutes (60, shown once a time is set, 1 to 1440) and templates for event title and description.

#### Feed choices live only in the address

The dialog's choices are not stored: after a page is loaded anew they are back at the defaults, and changing them means replacing the address in an existing subscription.
A copy button copies it.
