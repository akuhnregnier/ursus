# Rules for the whole meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## Goals

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

## Rules

### Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

### Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

### Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
This holds for adding and changing entries, random picks and reordering.

### Plan dates are calendar days without a time zone

An entry stores only a date.
Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

### Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
Meals that nobody had chosen were shopped for and cooked by mistake.

### A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.

### An overview of the plan covers at most 92 days

A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
Requests over years of entries stalled small home servers.

### Removing and switching off happen at once

Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.

### The planned scale goes where the meal goes

The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.

### A new meal is offered as dinner

Where a meal type has to be chosen for a new meal, in the planner's dialog and in Add to Plan, dinner is preselected, unlike the API, where a meal added without a type is a breakfast.

### Meal plan entry: a meal on a day or in a week

An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1).
The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert.
An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists.
The recipe may be of any household of the group, never of another group.

### An entry belongs to the household of its user

An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users.
Changing an entry never changes its user.
Every member of the household may read, add, change and remove entries of the plan; nobody outside it can.
The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.

### The order a household gave its meals stays

Entries are ordered by their position within one list: the day entries of a household on a date, or its week entries starting on a date.
People may arrange a list by hand.
Whatever adds, moves, copies or removes entries keeps the order of the others in every list; only reordering changes it.
Positions need not be consecutive.

### Week entries are not handed to whoever expects entries of a day

A week entry is planned for no specific day.
The list of entries returns week entries only when asked for them; today's meals, webhooks and the recipe history leave them out.
The calendar feed shows them as spanning the week, and a copy takes them along.

Why: Existing API clients expect every entry to be on a specific day.

### A meal plan rule tells how many recipes it leaves

Every new call that saves a meal plan rule answers with matchingRecipes, the number of recipes that satisfy that rule at that moment, and saves it also when the number is 0.
People found out only days later that their rule matched nothing.
