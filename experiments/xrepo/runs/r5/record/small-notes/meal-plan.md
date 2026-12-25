# Meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Applies to: Recipes.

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

## An entry belongs to the household of its user

An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users. Changing an entry never changes its user. Every member of the household may read, add, change and remove entries of the plan; nobody outside it can. The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.

## The order a household gave its meals stays

Entries are ordered by their position within one list: the day entries of a household on a date, or its week entries starting on a date. People may arrange a list by hand. Whatever adds, moves, copies or removes entries keeps the order of the others in every list; only reordering changes it. Positions need not be consecutive.

## Week entries are not handed to whoever expects entries of a day

A week entry is planned for no specific day. The list of entries returns week entries only when asked for them; today's meals, webhooks and the recipe history leave them out. The calendar feed shows them as spanning the week, and a copy takes them along.
