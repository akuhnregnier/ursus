# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Applies to: Recipes.

## Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

Applies to: Single entries through the API, Random picks and their rules.

## Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

Applies to: Single entries through the API, Random picks and their rules.

## Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing. This holds for adding and changing entries, random picks and reordering.

Applies to: Single entries through the API, Random picks and their rules, Order and copies of entries.

## Plan dates are calendar days without a time zone

An entry stores only a date. Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

Applies to: Reading the plan, Scheduled work on the plan, Calendar feed in detail.

## Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps. A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

Applies to: Single entries through the API, Order and copies of entries.

## Filling the plan leaves taken meals alone

Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped. People found a second dinner beside the one they had agreed on.

## Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose. Meals that nobody had chosen were shopped for and cooked by mistake.

## A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days. Seven copies looked like seven meals to cook.

## A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved. Somebody who never sees the plan would be counted on to cook.

## A copied entry starts without marks

Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it. Otherwise next week's meals looked already done.

## An overview of the plan covers at most 92 days

A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422. Requests over years of entries stalled small home servers.

## Shopping from the plan uses the planned scale

Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice. It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those had been shopped for.

Applies to: Shopping lists.

## Changing the plan leaves shopping lists alone

Nothing added from now on changes a shopping list because an entry was changed, moved or removed; items leave or change only by a call on the list. Things vanished from the list while somebody was standing in the shop.

Applies to: Shopping lists.

## A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged. Tidying up duplicates otherwise left holes in next week.

Applies to: Recipes.

## Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day. Dishes that were only planned, or planned for two meals, showed up as favourites.

Applies to: Recipes, What people add to recipes, and share links.

## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.

Applies to: the whole product.

## Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422. People lost the Sunday of their week.

Applies to: the whole product.

## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product.

## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

Applies to: Planner page: the plan over a range of dates, View page: reading the plan, Edit page: arranging the plan, Meal dialog: create or change a meal.

## Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate. A failed write without a message shows a generic failure notice.

Applies to: Edit page: arranging the plan, View page: reading the plan, Meal dialog: create or change a meal, Planning and shopping from the plan and recipes, Meal Plan Settings page: the plan rules, Subscribe to Calendar dialog.

## Removing and switching off happen at once

Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.

Applies to: View page: reading the plan, Edit page: arranging the plan, Meal Plan Settings page: the plan rules, Subscribe to Calendar dialog.

## The planned scale goes where the meal goes

The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.

Applies to: View page: reading the plan, Planning and shopping from the plan and recipes.

## A new meal is offered as dinner

Where a meal type has to be chosen for a new meal, in the planner's dialog and in Add to Plan, dinner is preselected, unlike the API, where a meal added without a type is a breakfast.

Applies to: Meal dialog: create or change a meal, Planning and shopping from the plan and recipes.

## The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now. A user moved to another household takes all their entries, past ones included, into that household's plan.

Why: The plan's household comes from the entry's user.

Applies to: Reading the plan, Calendar feed in detail, Scheduled work on the plan.

## Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

Applies to: Reading the plan.

## Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

Applies to: Single entries through the API, Random picks and their rules.

## Existing plans were numbered on upgrade

When hand ordering was introduced, the entries already stored got positions by meal type order, and within a type the newest first.

Why: Positions did not exist before and every list needed a starting order.

Applies to: Order and copies of entries.

## Meal plan entry: a meal on a day or in a week

An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists. The recipe may be of any household of the group, never of another group.

## Planned entries

Add, read, change, order and remove the entries of the plan.

### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201. Without a meal type it is a breakfast. It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end. A recipe of another group answers 404. Subscribers to new meal plan entries are notified.

Follows: Meal plan entry: a meal on a day or in a week.

### Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A recipe of another group answers 404. Subscribers to changed entries are notified.

Follows: Meal plan entry: a meal on a day or in a week.

### Removing an entry

DELETE /api/households/mealplans/{id} removes the entry and answers with it. Subscribers to deleted entries are notified.

Follows: Meal plan entry: a meal on a day or in a week.

### Listing the plan

GET /api/households/mealplans pages through the household's entries, by date and position ascending unless another order is asked for. start_date and end_date limit the dates, both included. With include_week_entries, a week entry that started before start_date but ends on or after it is included.

Follows: Meal plan entry: a meal on a day or in a week.

### Today's meals

GET /api/households/mealplans/today returns the household's day entries dated today in the server's time zone, in position order.

Follows: Meal plan entry: a meal on a day or in a week.

### Reordering days and weeks

PUT /api/households/mealplans/reorder takes lists (a date, day or week) with the ids of their entries in the wanted order; entries may move between the given lists, lists not given stay as they are, and it answers 204. The ids must be exactly the entries now in those lists, otherwise 409 and nothing changes. No list, a list given twice or an id given twice answers 422. Nobody is notified.

Follows: Meal plan entry: a meal on a day or in a week.

## Copy a stretch of the plan

A household repeats days of its plan elsewhere without entering them again.

### Copying moves every entry by the same number of days

POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape) and skippedDays. A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester. A week entry is copied when its week starts in the stretch and stays a week entry. The order within a day or week is that of the source.

Follows: Meal plan entry: a meal on a day or in a week.

### A copy covers at most 31 days

A copy is refused with 422 and changes nothing when endDate is before startDate, when the stretch is longer than 31 days, when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.

Follows: Meal plan entry: a meal on a day or in a week.

### Copy mode append (default) puts copies after what is there

With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.

Follows: Meal plan entry: a meal on a day or in a week.

### Copy mode replace clears the target days first

With mode replace, the household's entries dated on the target days, day and week entries of any member, are removed first, also when there is nothing to copy. Their removal is not announced.

Follows: Meal plan entry: a meal on a day or in a week.

### Copy mode skip leaves days with entries alone

With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays. Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry already starts, and such a date is not listed in skippedDays.

Follows: Meal plan entry: a meal on a day or in a week.

### A copy is all or nothing, of the plan as it was

Source and target may overlap: what is copied is the plan as it was before the copy. If anything fails, the plan is unchanged.

Follows: Meal plan entry: a meal on a day or in a week.

### A whole copy sends one notification

Whoever subscribes to new meal plan entries gets one notification for a whole copy, naming the number of entries and the first and last target day, not one per entry, and none if nothing was created or the copy failed.

Follows: Meal plan entry: a meal on a day or in a week.

## Random meals and plan rules

The product picks a recipe for the plan, limited by the household's rules.

### A household keeps plan rules

Under /api/households/mealplans/rules household members keep rules. A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types. An invalid query filter is refused.

Follows: Meal plan entry: a meal on a day or in a week.

### A random meal obeys the matching rules

POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types. A week entry matches only rules for all days. Recipes of every household of the group qualify unless a rule limits households. It is added and announced like any new entry. If no recipe matches, the answer is 404 and nothing is added.

Follows: Meal plan entry: a meal on a day or in a week.

## What acts on the plan

Calendar feed, webhooks, recipe history, and what happens to entries when what they hang on is deleted.

### The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later. Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description. A day entry whose type has a start time is timed; every other entry is an all-day event.

Follows: Meal plan entry: a meal on a day or in a week.

### The feed is off until a household manager enables it

The feed address holds a secret token of the household. There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404. Members can read the token. The household preferences neither show it nor clear it.

Follows: Meal plan entry: a meal on a day or in a week.

### Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now. Without entries nothing is sent.

Follows: Meal plan entry: a meal on a day or in a week.

### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back. A recipe already made today gets nothing more.

Follows: Meal plan entry: a meal on a day or in a week.

### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it. When a user is deleted, the entries they made are removed with them.

Follows: Meal plan entry: a meal on a day or in a week.

## Single entries through the API

One entry of the plan is created, read, replaced or deleted by its number under /api/households/mealplans.

### An entry needs a recipe or a title

An entry with neither a recipe nor a non-empty title is refused with 422; text alone is not enough. An entry may have both a recipe and a title.

### The recipe scale must be above zero

A recipe scale of 0 or below is refused with 422. Fractions are accepted and there is no upper limit.

### The server decides owner and position of a new entry

A new entry always belongs to the requester and their group, and its position is computed by the server. The answer carries the number, user, household, position and recipe summary.

### A change names the entry, group and user

The body of a change must contain id, groupId and userId besides the date, or it answers 422. The values sent for these three never alter the entry's number, group or user.

Builds on: Changes replace the whole item.

### Entries are deleted one at a time

The API deletes a single entry per call, by number. Only a copy in replace mode removes several at once.

## Reading the plan

The plan is read as a paged list, as the list of today's meals, or one entry at a time, with each entry's recipe summary.

### The plan list returns 50 entries per page

Without paging parameters the list holds the first 50 entries. perPage=-1 returns all of them and page=-1 the last page.

### A chosen sort order is descending by default

The default order by date and position is ascending, and orderDirection=desc reverses it. When the caller names orderBy without a direction, the order is descending.

### Invalid filters and sort fields are refused

An invalid queryFilter or orderBy on the plan list answers 400.

### A query filter narrows the date range

A queryFilter given to the plan list is applied together with start_date, end_date and the week entry choice; all of them must hold.

### The plan list has no next or previous links

The answer of the plan list gives page, page size, total and page count, but its next and previous fields are always empty.

### Today's meals come as a plain list

The call for today's meals takes no parameters and returns all of today's day entries as an array without paging, empty when nothing is planned.

Builds on: Plan dates are calendar days without a time zone.

## Order and copies of entries

Entries are arranged by hand with the reorder call and repeated on other days with the copy call.

### A reorder names lists by date and week flag

The reorder body is an array of date, optional end date and entry ids. A list may be given with no ids, which is how all its entries are moved into other given lists.

### Reordering changes dates but not meal types

An entry moved to another list takes that list's date and becomes a day or week entry accordingly, keeping its meal type. The given order wins over the order of meal types, and the lists are numbered from 0.

### A stale reorder asks for a refresh

When the ids no longer match the lists, the 409 answer says that the meal plan entries changed and to refresh and try again. This message is in English whatever the request's language.

### A copy takes every member's entries

Entries of all members in the source days are copied, and the copies belong to the person who copied. Later recipe history events for them carry that person's name.

### Copying an empty stretch succeeds

A copy whose source days have no entries answers 201 with an empty created list. In replace mode it still empties the target days.

### The copy result is sorted

The created entries are listed by date, day entries before week entries, then by position. skippedDays is in date order and is empty in the other modes.

### Replace keeps a week that began earlier

Replace removes week entries that start on a target day. A week entry that started before the first target day stays, although it covers some of the target days.

## Random picks and their rules

Plan rules are stored per household and narrow the recipes a random pick may choose from.

### Without rules any recipe can be picked

When no rule matches the day and meal type, a random pick chooses among all recipes of the group.

### Random picks may repeat

A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.

### A random pick answers 200 with a plain entry

The call answers 200, not 201. The entry has the recipe, a scale of 1 and no title or text.

### Rating filters are judged for the requester

A rule that filters on user-specific recipe data, such as ratings, is evaluated for the member asking for the pick, so members can get different candidates from the same rules.

### The empty pick says the rules matched nothing

The 404 of a random pick without candidates carries the message "No recipes match your rules" in the request's language.

### A rule without limits applies everywhere

A new rule defaults to all days, all meal types and an empty filter, which restricts nothing. Creating it answers 201.

### Rules are listed newest first

The rule list is paged, 50 per page, newest first unless another order is asked for, with links to the next and previous page.

### Rules are returned with their filter taken apart

Each rule is returned with its filter string and the same filter split into parts. A stored string that can no longer be parsed is returned with empty parts instead of failing.

### An invalid rule filter answers 422

Creating or changing a rule whose filter string cannot be applied to recipes answers 422 and leaves the rules as they were.

## Calendar feed in detail

The secret feed address returns an iCalendar file whose content and look are set by query parameters.

### The feed is a calendar named after the household

The feed is served as text/calendar with the file name mealplan.ics and no-cache, named "Mealie - <household>". It suggests that calendar apps refresh it every hour.

### The feed has no upper date limit

The feed holds every entry dated from 90 days before today (UTC) onwards, however far ahead. A week entry counts by its start date.

### The feed can be narrowed by type and recipe

types, which may be repeated, limits the feed to those meal types; by default all appear. includeNotes=false leaves out entries without a recipe.

### Timed events last an hour by default

A meal type given a start time, such as dinner=18:00, becomes a timed event lasting duration minutes, 60 by default and between 1 and 1440. Other values answer 422.

### Start times are read in the server's zone unless told otherwise

tz takes an IANA time zone name for the start times and is announced in the calendar; without it the server's zone is used. An unknown name answers 422.

Builds on: Timed events last an hour by default.

### Titles and descriptions come from templates

summary and description are templates of up to 500 characters with ${field} placeholders; longer ones answer 422. By default the title is the meal type and the recipe name or entry title, and the description the entry's text and the recipe link.

### Placeholders without a value are empty

Unknown placeholders and missing values are replaced by nothing, and the blank lines this leaves are collapsed. Recipe placeholders such as servings, times, tags or tools are filled only for entries with a recipe.

Builds on: Titles and descriptions come from templates.

### Servings in the feed are scaled

The servings and yield placeholders are the recipe's values times the entry's recipe scale, counting a missing or zero value as 1.

Builds on: Titles and descriptions come from templates.

### Events carry categories and a link and block no time

Each event is categorised with its meal type and the recipe's categories, links to the recipe if it has one, and is marked as not busy.

### Edits reach subscribed calendars as updates

An event keeps the same identifier for as long as its entry exists. Its modification time and sequence number follow the later of the entry's and the recipe's last change.

## Notifications about the plan

Creating, changing, deleting and copying entries raise events for the household's notifiers.

### Notifications go out after the answer

Plan notifications are sent in the background after the call has answered, so a notifier that fails does not turn a successful change into an error.

Applies to: Notifications about the plan, Single entries through the API, Order and copies of entries, Random picks and their rules.

### Notification texts follow the requester's language

The title and message of a plan notification are written in the language of the request that changed the plan, not in a language of the recipient. The meal type in the message is translated too.

Applies to: Notifications about the plan.

### Each kind of change is subscribed separately

A household's notifier has separate options for new, changed and deleted meal plan entries, all off by default. Only enabled notifiers of that household receive them.

### Custom notifier addresses receive entry data

Notifiers with json, xml or form addresses also receive the event type, entry number, date, end date and the recipe's id, name and slug. For a copy they receive all new entry numbers and the first and last target day.

## Scheduled work on the plan

Webhooks and the recipe history read the plan in the background.

### Webhooks fire on a five-minute check

A webhook is due when its scheduled time of day, held in UTC, falls after the previous check and no later than the current one, also across midnight. Checks run every 5 minutes, so delivery can lag by about that much.

### Missed webhook times are not caught up

The time of the previous check is kept only in memory. Scheduled times that pass while the application is stopped are not sent after it starts again.

Builds on: Webhooks fire on a five-minute check.

### An unreachable webhook can stop the run

Each webhook is posted with a 15-second timeout and its response status is ignored. A connection that fails or is blocked by the host lists ends that run, so webhooks not yet sent in it are skipped.

### Webhooks of today can be fired again

A household manager can rerun the household's enabled webhooks scheduled between midnight and now. This also resets the time of the last check for the whole server, so other households' webhooks that became due since the last check are skipped.

Builds on: Webhooks fire on a five-minute check.

### A webhook test sends no meals

Testing a webhook posts a test message with an empty body list right away in the background, whatever its scheduled time or enabled state.

### History entries name the meal

The history entry says the user made this for breakfast, lunch, dinner and so on, or made it as a side, and is translated into each reader's language when shown.

### A recipe planned twice today is recorded twice

If a recipe not yet made today is planned in several of today's entries, one run records a timeline event for each of them and sets the last-made date once.

### Meals added after the daily run are not recorded

The recipe history looks only at the current day when its task runs. An entry added for today afterwards, or for a day on which the application was not running at that time, never reaches the history.

### Recording planned meals raises recipe updates

Each recorded timeline event and each moved last-made date raises a recipe-updated event for the household's notifiers.

## Planner page: the plan over a range of dates

Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".

### Planner view choices are remembered in the browser

The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage. They are not saved on the server, so another browser or device starts from the defaults.

Applies to: Planner page: the plan over a range of dates, Meal dialog: create or change a meal, Planning and shopping from the plan and recipes.

### Weeks and calendars start on the household's first day

Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set. Opening the planner reads the household preference again, so a change made elsewhere takes effect.

Applies to: Planner page: the plan over a range of dates, Meal dialog: create or change a meal, Planning and shopping from the plan and recipes.

### Weeks stand apart from days

A week's section spans the full width above its days, with a tinted background and a heading giving its first and last date, and its meals sit side by side.

Why: A week spans the full row, so its meals are laid out side by side instead of in one long column, and the tint makes the week read as one block apart from the days.

Applies to: View page: reading the plan, Edit page: arranging the plan.

### Pages show the saved order as it is

The planner never re-sorts meals by meal type: what is shown is the order stored for the day or week.

Why: Headings must never change the saved meal order.

Applies to: View page: reading the plan, Edit page: arranging the plan.

### Weeks and Days modes

A toggle switches between Weeks, the default, and Days. Weeks mode shows whole weeks with a section for each week's meals; Days mode shows any range of days and leaves out meals planned for a week.

### Default range on opening

Without dates in the address, Weeks mode shows the current week and Days mode shows today and the 6 days after, with nothing in the past. Switching the mode throws away the chosen range and returns to that mode's default.

Builds on: Weeks and Days modes.

### Changing the default range

The date range menu has number fields for how many days or weeks to show (at least 1; weeks include the current one) and how many past ones (at least 0), matching the current mode. They set what a fresh visit shows.

Builds on: Default range on opening.

### The shown range is in the address

The first and last day shown are written into the address as start and end, so a reload or a shared address shows the same range, and switching between view and edit keeps it. A date that cannot be read is replaced by the default.

### Arrows step by the length of the range

The arrows beside the date range move it back or forward by as many days as are currently shown.

### Picking a range in the calendar

The date range button opens a calendar in which two clicks choose a first and last day, in either order. In Weeks mode the choice is widened to the whole weeks it touches.

Builds on: Weeks and Days modes.

### Days mode counts the hidden week meals

When the shown range in Days mode has meals planned for a week, the Weeks button carries a badge with their number and a tooltip saying to switch to Weeks to see them.

Builds on: Weeks and Days modes.

### Week meals survive a change of the first day

Week meals are grouped by their own dates. After the household changes its first day of the week, earlier week meals still appear, as a week section without days.

Builds on: Weeks and Days modes.

### Today and this week are highlighted

The heading of today's day, and of the week that contains today, is shown in bold in the primary color.

### Planner as the start page

The planner can be chosen as the default activity a user lands on; the menu entry and that choice lead to the view page. The planner's bare address and old /group/mealplan addresses are redirected to the current pages.

## View page: reading the plan

The view page shows each day, and in Weeks mode each week, with its meals as recipe or note cards under meal type headings.

### Headings follow the saved order

Within a day or week, neighbouring meals of the same type share one heading. Meals of one type separated by another type get the heading twice.

### Menu of a planned meal

On the view page a recipe card's menu starts with "Remove from Meal Plan" and "Edit Meal Plan", followed by the recipe actions, including download, add to plan, add to list and share. A note's menu has only the first two.

### A card opens the recipe at the planned scale

Opening a recipe from a meal whose scale is not 1 passes the scale in the address, and the recipe page starts at it. A value that is not a positive number is ignored.

### Changing servings on the view page

Under each planned recipe a servings control changes that meal's scale by typing, plus or minus, or reset. A recipe without servings or yield counts as serving 1, and minus is disabled at 1 serving or less.

### Scale changes are saved after a short pause

The new scale is saved once it has been left alone for 400 ms, so several steps make one request. A change still waiting is saved at once when the control goes away, and a refresh of the plan meanwhile does not overwrite it.

Builds on: Changing servings on the view page.

### Cooking It Today turns a week meal into today's

On the view page every week meal, recipe or note, has a "Cooking It Today" button that moves it from the week to a day entry dated today.

## Edit page: arranging the plan

The edit page lets people add, change, drag, retype, randomize and delete the planned meals.

### Randomize never loses the current meal

If no replacement can be added, for example because no recipe matches the rules, the old meal stays.

Why: The new random entry is created first, so a failure does not lose the current entry.

Applies to: Edit page: arranging the plan.

### Buttons under each day and week

On the edit page each day and week has buttons for New, Random Dinner, Random Side and Random Meal, the last offering breakfast, lunch, side, snack, drink and dessert. New opens the meal dialog with that date, or with the week chosen.

### Dragging meals to reorder or move them

Meals can be dragged within a day or week and between days and weeks; moving between a day and a week changes the kind of entry. On wider screens the whole card drags, on small screens only the arrows button, and touch dragging starts after a 250 ms hold.

### A refused move reloads the plan

After a drag the plan is read again from the server. If saving the order failed, "Something Went Wrong!" is shown and the meals appear where the server has them.

Builds on: Dragging meals to reorder or move them.

### Clicking a meal edits it

On the edit page clicking a meal opens the meal dialog filled with it; recipe cards do not link to the recipe here.

### Changing the meal type from the card

The meal type chip on a card opens the list of meal types; picking one saves it at once and the meal keeps its position.

### Scaled meals are marked

On the edit page a recipe meal whose scale is not 1 shows a chip such as "2x", with at most two decimals.

### Randomize swaps a planned recipe

The dice button on a recipe meal adds a random recipe of the same date or week and meal type, then removes the old entry. The replacement has scale 1 and is placed like a new entry, so it may not keep the old position.

## Meal dialog: create or change a meal

A dialog creates a new meal or changes a planned one, choosing recipe or note, date or week, meal type and scale.

### A saved meal is either a recipe or a note

Saving from the dialog in recipe mode clears title and note text; saving in note mode drops the recipe and sets the scale to 1.

Applies to: Meal dialog: create or change a meal, Planning and shopping from the plan and recipes.

### What the dialog starts with

A new meal starts as a recipe entry for dinner at scale 1 on the chosen day or week. An existing meal opens with its own values, as a note if it has no recipe, titled "Update this Meal Plan" instead of "Create a New Meal Plan".

### When the dialog can be submitted

In recipe mode the submit button is disabled until a recipe is selected; in note mode until the title has more than spaces.

### Plan for the whole week

The switch "Plan for the whole week" turns the chosen day into the week containing it, shows the week's dates and highlights it in the calendar. It is offered in Weeks mode, and in Days mode only when the dialog was opened on a week meal.

Builds on: Meal dialog: create or change a meal.

### The calendar marks planned days

Calendars in the meal dialogs mark days that already have day meals: in the primary color when one is of the chosen meal type, grey otherwise. Week meals are not marked, and meals are loaded from one month before to two months after the month in view.

### Finding a recipe in the dialog

Recipes are listed by name and can be searched and narrowed with filter chips; results update 300 ms after the last change. The first load brings up to 40 recipes and scrolling loads 20 more at a time. Search and chips are emptied each time the dialog opens.

### The recipe list obeys the plan rules

The list offers only recipes matching all rules that apply to the chosen date and meal type, combined with the chips. A week meal is matched only by rules for all days.

Builds on: Finding a recipe in the dialog.

### Ignore Planner Rules

A switch lifts the rule filter. It is disabled when no rule applies and is off again each time the dialog opens. When the rules leave no recipes, a message says "No recipes match your meal plan rules" with a button to ignore them.

Builds on: The recipe list obeys the plan rules.

### Rule changes reach the dialog after a reload

The meal dialog reads the rules once and keeps them while the app stays open. Rules added, changed or deleted afterwards affect its recipe list only after the page is reloaded.

Builds on: The recipe list obeys the plan rules.

### Scale in the dialog

A selected recipe can be given a number of servings. Choosing a different recipe sets the scale back to 1.

## Planning and shopping from the plan and recipes

Recipes can be put on the plan from outside the planner, and the planned recipes can be put on shopping lists.

### Add to Plan from a recipe

The menu of a recipe page or card offers "Add to Plan" to signed-in members, with a dialog for date, meal type (dinner at first, today's date) and, in Weeks mode, the whole week. The meal takes the scale the recipe is shown at.

### Result of adding from a recipe

Success shows "Recipe added to meal plan" with a View action leading to the planner; otherwise "Failed to add recipe to meal plan" is shown.

Builds on: Add to Plan from a recipe.

### The add dialog keeps the last choices

Reopening the Add to Plan dialog from the same menu shows the date, meal type and whole-week setting chosen before.

Builds on: Add to Plan from a recipe.

### Add All to List

The planner's overflow menu puts the recipes of all meals shown onto a shopping list, each at its planned scale. It is disabled when none of the shown meals has a recipe, and in Days mode week meals are not included.

### Add Day or Week to List

On the view page each day and week has a menu with "Add Day to List" or "Add Week to List", disabled when it has no recipes, next to New and the random choices. The edit page has no such item.

### Choosing meal plan notifications

On the notifiers page each notifier has a Meal plan group with separate options for created, updated and deleted entries.

## Meal Plan Settings page: the plan rules

The settings page, reached from the planner's overflow menu, creates, lists, edits and deletes the household's meal plan rules.

### Creating a rule

A new rule starts with day Any and meal type Any, and Create is disabled until the recipe filter has content. A sentence below says to which days and meal types it will apply, and after creating, the form is emptied.

### Weekday rules warn about week meals

When a specific weekday is chosen, the form says that such rules don't apply to meals planned for a whole week.

Builds on: Creating a rule.

### Rules are listed with a summary

Each rule shows a heading for its days and meal types and a read-only summary of its filter. The heading uses the stored English names of day and type, such as "Applies on mondays".

### Editing and deleting a rule

Edit opens the rule's form in place, and Update is disabled while the filter is empty. Delete removes the rule.

Builds on: Rules are listed with a summary.

### Unsaved rule edits stay on screen

Closing a rule's edit form with Edit does not undo changes: the heading keeps showing the unsaved day and meal type until the rules are read again.

Builds on: Editing and deleting a rule.

## Subscribe to Calendar dialog

A dialog in the planner's overflow menu turns the calendar link on and off and builds the address to subscribe to.

### The link carries only what differs from the defaults

The address always names the app language and adds the other choices only when they differ from the defaults; blank templates count as default, and the browser's time zone is added only when a start time is set. It updates as the choices change.

Why: The feed applies the same defaults itself, and blank templates fall back to them.

Applies to: Subscribe to Calendar dialog.

### Turning the link on and off

While the link is off, members who can manage the household see Turn On; others are told to ask such a member. When it is on, only managers see Turn Off and Reset; a hint says that both stop existing subscriptions.

### Choosing what the calendar shows

Anyone who opens the dialog can choose meal types (all at first), whether notes are included (yes at first), a start time per chosen type, the length in minutes (60, shown once a time is set, 1 to 1440) and templates for event title and description.

### Feed choices live only in the address

The dialog's choices are not stored: after a page is loaded anew they are back at the defaults, and changing them means replacing the address in an existing subscription. A copy button copies it.

Builds on: Choosing what the calendar shows.

## An entry belongs to the household of its user

An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users. Changing an entry never changes its user. Every member of the household may read, add, change and remove entries of the plan; nobody outside it can. The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.

## The order a household gave its meals stays

Entries are ordered by their position within one list: the day entries of a household on a date, or its week entries starting on a date. People may arrange a list by hand. Whatever adds, moves, copies or removes entries keeps the order of the others in every list; only reordering changes it. Positions need not be consecutive.

## Week entries are not handed to whoever expects entries of a day

A week entry is planned for no specific day. The list of entries returns week entries only when asked for them; today's meals, webhooks and the recipe history leave them out. The calendar feed shows them as spanning the week, and a copy takes them along.

Why: Existing API clients expect every entry to be on a specific day.
