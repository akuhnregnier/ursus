# Product notes

Mealie is a self-hosted recipe manager, meal planner and shopping list application. These notes specify only the meal plan so far.

With the meal plan, a household plans what it eats on a day or in a week. The rest of the product acts on that plan.

## Rules for the whole product

These rules are mandatory.

### Groups and households

Mealie splits its data into groups, and each group into households. Groups are completely isolated from each other. The households of a group share recipes and organizers. Meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes anything outside the scope of the requester. The one exception is the [calendar feed](#calendar-feed).

### Generated code

After a change of the API schemas, run the code generation to regenerate the TypeScript types, the schema exports and the test route helpers. Never edit them by hand.

### Translations

Add new or changed texts to the `en-US` locale files only. Crowdin manages all other locales. Never modify them. Tests do not hardcode non-English translations.

### Database migrations

Mealie runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.

## Meal plan entries

An entry is a meal on a day or in a week. It has:

- a date
- a meal type: in order, breakfast, lunch, dinner, side, snack, drink or dessert
- a recipe, or a title with optional text
- a recipe scale greater than 0 (default 1)

A day entry has no end date. A week entry has an end date exactly 6 days after its date. No other length exists.

The recipe can belong to any household of the group, but never to another group. A request that adds or changes an entry with a recipe of another group gets a 404.

### Ownership and access

An entry belongs to the user who made it, and through that user to a household. The plan of a household is the entries of its users. A change to an entry never changes its user. Every member of the household can read, add, change and remove entries of the plan. Nobody outside the household can, apart from reads through the calendar feed.

### Order

A list is either the day entries of a household on a date, or its week entries that start on a date. Each entry has a position within its list. People can arrange a list by hand.

This rule is mandatory: the order that a household gave its meals stays. Only a reorder changes the order of the other entries. An add, move, copy or removal keeps their order in every list. Positions do not need to be consecutive.

### Week entries

A week entry is planned for no specific day. Therefore, code that expects the entries of a day does not get week entries:

- The entry list returns them only on request.
- Today's meals, webhooks and the recipe history leave them out.

The calendar feed shows a week entry across its week, and a copy takes week entries along.

## Managing entries

All paths are under `/api/households/mealplans`.

### Add an entry

`POST /api/households/mealplans` adds an entry of the requester and answers 201. Without a meal type, the entry is a breakfast. Subscribers to new meal plan entries get a notification.

The entry goes into its list by meal type:

1. After the last entry of the same meal type.
2. If there is none, before the first entry of a later type.
3. Otherwise, at the end.

### Change an entry

`PUT /api/households/mealplans/{id}` changes an entry. If the date changes, or the entry changes between day entry and week entry, it goes into the new list by meal type, like a new entry. Otherwise it keeps its position, even if its meal type changes. Subscribers to changed entries get a notification.

### Remove an entry

`DELETE /api/households/mealplans/{id}` removes the entry and answers with it. Subscribers to deleted entries get a notification.

### List entries

`GET /api/households/mealplans` pages through the entries of the household. The default order is by date and position, ascending. A request can ask for another order.

`start_date` and `end_date` limit the dates, and both are included. With `include_week_entries`, the result also has a week entry that started before `start_date` but ends on or after it.

### Today's meals

`GET /api/households/mealplans/today` returns the day entries of the household for today, in position order. "Today" uses the time zone of the server.

### Reorder

`PUT /api/households/mealplans/reorder` takes lists (a date, day or week), each with the ids of its entries in the wanted order. It answers 204.

- Entries can move between the given lists.
- Lists that the request does not give stay as they are.
- The ids must be exactly the entries that are now in the given lists. Otherwise the answer is 409 and nothing changes.
- A request with no list, a list given twice or an id given twice gets a 422.
- Nobody gets a notification.

## Copying part of the plan

A copy lets a household repeat days of its plan without a new entry of each meal.

`POST /api/households/mealplans/copy` takes `startDate`, `endDate` (both included), `targetStartDate` and `mode`. It copies the entries of the household in those days, so that the first day lands on `targetStartDate`. Every entry moves by the same number of days. The answer is 201 with `created` (entries in the usual shape) and `skippedDays`.

- A copy has the meal type, recipe or title and text, and recipe scale of its source.
- A copy belongs to the requester.
- The copy includes a week entry when its week starts in the source days. It stays a week entry.
- The order within a day or week is the order of the source.

### Modes

| Mode | Behavior |
| --- | --- |
| `append` (default) | The entries on the target days stay. The copies follow them in their lists. |
| `replace` | First removes the entries of the household dated on the target days: day and week entries of any member. This occurs even if there is nothing to copy. These removals send no notification. |
| `skip` | A target day that already has day entries gets no copies, and `skippedDays` lists it. |

In `skip` mode, Mealie judges day lists and week lists separately. A week entry does not occupy its day. Mealie does not copy week entries onto a date where a week entry already starts, and `skippedDays` does not list such a date.

### All or nothing

Source and target days can overlap. Mealie copies the plan as it was before the copy. If anything fails, the plan does not change.

### Limits

The request gets a 422 and changes nothing if:

- `endDate` is before `startDate`
- the source is longer than 31 days
- the target is so late that a copied week cannot have a date
- `mode` is not `append`, `replace` or `skip`

### Notification

Subscribers to new meal plan entries get one notification for the whole copy, not one for each entry. It gives the number of entries and the first and last target day. If the copy creates nothing or fails, they get none.

## Random meals and plan rules

Mealie can pick a recipe for the plan, within the rules of the household.

### Plan rules

Household members keep rules under `/api/households/mealplans/rules`. A rule limits recipes with a query filter. It applies to one weekday or all days, and to one meal type or all types. Mealie refuses an invalid query filter.

### Random meal

`POST /api/households/mealplans/random` takes `date`, an optional `endDate` and a meal type (default dinner). It adds one random recipe.

- The recipe satisfies all rules of the household for that weekday or all days, and for that meal type or all types.
- A week entry matches only rules for all days.
- Recipes of every household of the group qualify, unless a rule limits households.
- Mealie adds the entry and sends notifications as for any new entry.
- If no recipe matches, the answer is 404 and Mealie adds nothing.

## What else acts on the plan

### Calendar feed

`GET /api/households/mealplans/ical/{token}` returns the plan of the household as an iCal calendar. It needs no login: whoever holds the secret feed address can read the plan.

The feed has the day and week entries dated within the last 90 days or later. Query parameters select:

- meal types
- whether entries without a recipe appear
- time zone and language
- start time for each meal type, and duration
- templates for title and description

A day entry whose meal type has a start time is a timed event. Every other entry is an all-day event.

#### Feed token

The feed address holds a secret token of the household. The feed is off until someone with permission to manage the household creates a token. A new token replaces the old one. Deletion of the token disables the feed. An unknown or old token gets a 404. Members can read the token. The household preferences do not show or clear it.

### Webhooks

An enabled webhook of a household runs at its scheduled time of day. It receives the day entries of the household for the dates from the previous run up to now. If there are no entries, Mealie sends nothing.

### Recipe history

A daily task handles each of today's day entries that has a recipe. It records a timeline event in the name of the user of the entry. It also sets the last-made date of that recipe for the household, but never moves a later date back. A recipe that was already made today gets nothing more.

### Deleted recipes and users

When someone deletes a recipe, Mealie removes the entries that plan it. When someone deletes a user, Mealie removes the entries that the user made.
