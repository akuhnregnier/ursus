# Planner pages

## Rules

### The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

### Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
A failed write without a message shows a generic failure notice.

### Planner page: the plan over a range of dates

Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".

#### Planner view choices are remembered in the browser

The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
They are not saved on the server, so another browser or device starts from the defaults.

#### Weeks and calendars start on the household's first day

Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
Opening the planner reads the household preference again, so a change made elsewhere takes effect.

#### Weeks stand apart from days

A week's section spans the full width above its days, with a tinted background and a heading giving its first and last date, and its meals sit side by side.

Why: A week spans the full row, so its meals are laid out side by side instead of in one long column, and the tint makes the week read as one block apart from the days.

#### Pages show the saved order as it is

The planner never re-sorts meals by meal type: what is shown is the order stored for the day or week.

Why: Headings must never change the saved meal order.

#### Weeks and Days modes

A toggle switches between Weeks, the default, and Days.
Weeks mode shows whole weeks with a section for each week's meals; Days mode shows any range of days and leaves out meals planned for a week.

#### Default range on opening

Without dates in the address, Weeks mode shows the current week and Days mode shows today and the 6 days after, with nothing in the past.
Switching the mode throws away the chosen range and returns to that mode's default.

#### Changing the default range

The date range menu has number fields for how many days or weeks to show (at least 1; weeks include the current one) and how many past ones (at least 0), matching the current mode.
They set what a fresh visit shows.

#### The shown range is in the address

The first and last day shown are written into the address as start and end, so a reload or a shared address shows the same range, and switching between view and edit keeps it.
A date that cannot be read is replaced by the default.

#### Arrows step by the length of the range

The arrows beside the date range move it back or forward by as many days as are currently shown.

#### Picking a range in the calendar

The date range button opens a calendar in which two clicks choose a first and last day, in either order.
In Weeks mode the choice is widened to the whole weeks it touches.

#### Days mode counts the hidden week meals

When the shown range in Days mode has meals planned for a week, the Weeks button carries a badge with their number and a tooltip saying to switch to Weeks to see them.

#### Week meals survive a change of the first day

Week meals are grouped by their own dates.
After the household changes its first day of the week, earlier week meals still appear, as a week section without days.

#### Today and this week are highlighted

The heading of today's day, and of the week that contains today, is shown in bold in the primary color.

#### Planner as the start page

The planner can be chosen as the default activity a user lands on; the menu entry and that choice lead to the view page.
The planner's bare address and old /group/mealplan addresses are redirected to the current pages.

### View page: reading the plan

The view page shows each day, and in Weeks mode each week, with its meals as recipe or note cards under meal type headings.

#### Headings follow the saved order

Within a day or week, neighbouring meals of the same type share one heading.
Meals of one type separated by another type get the heading twice.

#### Menu of a planned meal

On the view page a recipe card's menu starts with "Remove from Meal Plan" and "Edit Meal Plan", followed by the recipe actions, including download, add to plan, add to list and share.
A note's menu has only the first two.

#### A card opens the recipe at the planned scale

Opening a recipe from a meal whose scale is not 1 passes the scale in the address, and the recipe page starts at it.
A value that is not a positive number is ignored.

#### Changing servings on the view page

Under each planned recipe a servings control changes that meal's scale by typing, plus or minus, or reset.
A recipe without servings or yield counts as serving 1, and minus is disabled at 1 serving or less.

#### Scale changes are saved after a short pause

The new scale is saved once it has been left alone for 400 ms, so several steps make one request.
A change still waiting is saved at once when the control goes away, and a refresh of the plan meanwhile does not overwrite it.

#### Cooking It Today turns a week meal into today's

On the view page every week meal, recipe or note, has a "Cooking It Today" button that moves it from the week to a day entry dated today.

### Edit page: arranging the plan

The edit page lets people add, change, drag, retype, randomize and delete the planned meals.

#### Randomize never loses the current meal

If no replacement can be added, for example because no recipe matches the rules, the old meal stays.

#### Buttons under each day and week

On the edit page each day and week has buttons for New, Random Dinner, Random Side and Random Meal, the last offering breakfast, lunch, side, snack, drink and dessert.
New opens the meal dialog with that date, or with the week chosen.

#### Dragging meals to reorder or move them

Meals can be dragged within a day or week and between days and weeks; moving between a day and a week changes the kind of entry.
On wider screens the whole card drags, on small screens only the arrows button, and touch dragging starts after a 250 ms hold.

#### A refused move reloads the plan

After a drag the plan is read again from the server.
If saving the order failed, "Something Went Wrong!" is shown and the meals appear where the server has them.

#### Clicking a meal edits it

On the edit page clicking a meal opens the meal dialog filled with it; recipe cards do not link to the recipe here.

#### Changing the meal type from the card

The meal type chip on a card opens the list of meal types; picking one saves it at once and the meal keeps its position.

#### Scaled meals are marked

On the edit page a recipe meal whose scale is not 1 shows a chip such as "2x", with at most two decimals.

#### Randomize swaps a planned recipe

The dice button on a recipe meal adds a random recipe of the same date or week and meal type, then removes the old entry.
The replacement has scale 1 and is placed like a new entry, so it may not keep the old position.

### Meal dialog: create or change a meal

A dialog creates a new meal or changes a planned one, choosing recipe or note, date or week, meal type and scale.

#### A saved meal is either a recipe or a note

Saving from the dialog in recipe mode clears title and note text; saving in note mode drops the recipe and sets the scale to 1.

#### What the dialog starts with

A new meal starts as a recipe entry for dinner at scale 1 on the chosen day or week.
An existing meal opens with its own values, as a note if it has no recipe, titled "Update this Meal Plan" instead of "Create a New Meal Plan".

#### When the dialog can be submitted

In recipe mode the submit button is disabled until a recipe is selected; in note mode until the title has more than spaces.

#### Plan for the whole week

The switch "Plan for the whole week" turns the chosen day into the week containing it, shows the week's dates and highlights it in the calendar.
It is offered in Weeks mode, and in Days mode only when the dialog was opened on a week meal.

#### The calendar marks planned days

Calendars in the meal dialogs mark days that already have day meals: in the primary color when one is of the chosen meal type, grey otherwise.
Week meals are not marked, and meals are loaded from one month before to two months after the month in view.

#### Finding a recipe in the dialog

Recipes are listed by name and can be searched and narrowed with filter chips; results update 300 ms after the last change.
The first load brings up to 40 recipes and scrolling loads 20 more at a time.
Search and chips are emptied each time the dialog opens.

#### The recipe list obeys the plan rules

The list offers only recipes matching all rules that apply to the chosen date and meal type, combined with the chips.
A week meal is matched only by rules for all days.

#### Ignore Planner Rules

A switch lifts the rule filter.
It is disabled when no rule applies and is off again each time the dialog opens.
When the rules leave no recipes, a message says "No recipes match your meal plan rules" with a button to ignore them.

#### Rule changes reach the dialog after a reload

The meal dialog reads the rules once and keeps them while the app stays open.
Rules added, changed or deleted afterwards affect its recipe list only after the page is reloaded.

#### Scale in the dialog

A selected recipe can be given a number of servings.
Choosing a different recipe sets the scale back to 1.

### Planning and shopping from the plan and recipes

Recipes can be put on the plan from outside the planner, and the planned recipes can be put on shopping lists.

#### Add to Plan from a recipe

The menu of a recipe page or card offers "Add to Plan" to signed-in members, with a dialog for date, meal type (dinner at first, today's date) and, in Weeks mode, the whole week.
The meal takes the scale the recipe is shown at.

#### Result of adding from a recipe

Success shows "Recipe added to meal plan" with a View action leading to the planner; otherwise "Failed to add recipe to meal plan" is shown.

#### The add dialog keeps the last choices

Reopening the Add to Plan dialog from the same menu shows the date, meal type and whole-week setting chosen before.

#### Add All to List

The planner's overflow menu puts the recipes of all meals shown onto a shopping list, each at its planned scale.
It is disabled when none of the shown meals has a recipe, and in Days mode week meals are not included.

#### Add Day or Week to List

On the view page each day and week has a menu with "Add Day to List" or "Add Week to List", disabled when it has no recipes, next to New and the random choices.
The edit page has no such item.

#### Choosing meal plan notifications

On the notifiers page each notifier has a Meal plan group with separate options for created, updated and deleted entries.

### Meal Plan Settings page: the plan rules

The settings page, reached from the planner's overflow menu, creates, lists, edits and deletes the household's meal plan rules.

#### Creating a rule

A new rule starts with day Any and meal type Any, and Create is disabled until the recipe filter has content.
A sentence below says to which days and meal types it will apply, and after creating, the form is emptied.

#### Weekday rules warn about week meals

When a specific weekday is chosen, the form says that such rules don't apply to meals planned for a whole week.

#### Rules are listed with a summary

Each rule shows a heading for its days and meal types and a read-only summary of its filter.
The heading uses the stored English names of day and type, such as "Applies on mondays".

#### Editing and deleting a rule

Edit opens the rule's form in place, and Update is disabled while the filter is empty.
Delete removes the rule.

#### Unsaved rule edits stay on screen

Closing a rule's edit form with Edit does not undo changes: the heading keeps showing the unsaved day and meal type until the rules are read again.
