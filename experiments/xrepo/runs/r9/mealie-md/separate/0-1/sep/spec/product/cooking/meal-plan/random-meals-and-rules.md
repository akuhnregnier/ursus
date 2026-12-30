# Meal plan rules

## Rules

### Filling the plan leaves taken meals alone

Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
People found a second dinner beside the one they had agreed on.

### Random meals and plan rules

The product picks a recipe for the plan, limited by the household's rules.

#### A household keeps plan rules

Under /api/households/mealplans/rules household members keep rules.
A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
An invalid query filter is refused.

#### A random meal obeys the matching rules

POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
A week entry matches only rules for all days.
Recipes of every household of the group qualify unless a rule limits households.
It is added and announced like any new entry.
If no recipe matches, the answer is 404 and nothing is added.

### Random picks and their rules

Plan rules are stored per household and narrow the recipes a random pick may choose from.

#### Without rules any recipe can be picked

When no rule matches the day and meal type, a random pick chooses among all recipes of the group.

#### Random picks may repeat

A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.

#### A random pick answers 200 with a plain entry

The call answers 200, not 201.
The entry has the recipe, a scale of 1 and no title or text.

#### Rating filters are judged for the requester

A rule that filters on user-specific recipe data, such as ratings, is evaluated for the member asking for the pick, so members can get different candidates from the same rules.

#### The empty pick says the rules matched nothing

The 404 of a random pick without candidates carries the message "No recipes match your rules" in the request's language.

#### A rule without limits applies everywhere

A new rule defaults to all days, all meal types and an empty filter, which restricts nothing.
Creating it answers 201.

#### Rules are listed newest first

The rule list is paged, 50 per page, newest first unless another order is asked for, with links to the next and previous page.

#### Rules are returned with their filter taken apart

Each rule is returned with its filter string and the same filter split into parts.
A stored string that can no longer be parsed is returned with empty parts instead of failing.

#### An invalid rule filter answers 422

Creating or changing a rule whose filter string cannot be applied to recipes answers 422 and leaves the rules as they were.

### Meal plan rule calls

Storing and reading the rules that limit which recipes are picked at random for the plan.

#### An empty rule limits nothing

A rule created with an empty body applies to all days and all meal types and has an empty filter.
Days and meal types outside the fixed lists are refused with 422.

#### Any member can change or remove rules

Adding, changing and removing meal plan rules currently check no permission, so every member of the household can do all three.

#### A rule is returned with its filter parsed

A rule carries the filter text and its parsed parts.
A stored filter that can no longer be parsed is logged and returned with empty parts instead of failing the request.

#### Rules limit only random picks

Meal plan rules are applied when a random entry is made; entries that people add or change with a recipe of their choice are not checked against them.

### Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

#### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content.
After a rule is created the form is reset.

#### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries.
A sentence below the filter sums up which days and meal types the rule will apply to.

#### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips.
Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

#### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.
