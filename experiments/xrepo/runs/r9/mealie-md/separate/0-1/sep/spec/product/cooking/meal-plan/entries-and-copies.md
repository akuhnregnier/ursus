# Meal plan entries

## Rules

### Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

### A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
Somebody who never sees the plan would be counted on to cook.

### A copied entry starts without marks

Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
Otherwise next week's meals looked already done.

### A moved user takes their entries along

A user moved to another household takes all their entries, past ones included, into that household's plan.

### Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

### Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

### Planned entries

Add, read, change, order and remove the entries of the plan.

#### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201.
Without a meal type it is a breakfast.
It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
A recipe of another group answers 404.
Subscribers to new meal plan entries are notified.

#### Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry.
If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry.
Otherwise it keeps its position, also when its meal type changes.
A recipe of another group answers 404.
Subscribers to changed entries are notified.

#### Removing an entry

DELETE /api/households/mealplans/{id} removes the entry and answers with it.
Subscribers to deleted entries are notified.

#### Listing the plan

GET /api/households/mealplans pages through the household's entries, by date and position ascending unless another order is asked for. start_date and end_date limit the dates, both included.
With include_week_entries, a week entry that started before start_date but ends on or after it is included.

#### Today's meals

GET /api/households/mealplans/today returns the household's day entries dated today in the server's time zone, in position order.

#### Reordering days and weeks

PUT /api/households/mealplans/reorder takes lists (a date, day or week) with the ids of their entries in the wanted order; entries may move between the given lists, lists not given stay as they are, and it answers 204.
The ids must be exactly the entries now in those lists, otherwise 409 and nothing changes.
No list, a list given twice or an id given twice answers 422.
Nobody is notified.

### Copy a stretch of the plan

A household repeats days of its plan elsewhere without entering them again.

#### Copying moves every entry by the same number of days

POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape) and skippedDays.
A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester.
A week entry is copied when its week starts in the stretch and stays a week entry.
The order within a day or week is that of the source.

#### A copy covers at most 31 days

A copy is refused with 422 and changes nothing when endDate is before startDate, when the stretch is longer than 31 days, when the target lies so late that a copied week could not be dated, or when mode is not append, replace or skip.

#### Copy mode append (default) puts copies after what is there

With mode append, or none, the entries on the target days stay, and the copies follow them in their lists.

#### Copy mode replace clears the target days first

With mode replace, the household's entries dated on the target days, day and week entries of any member, are removed first, also when there is nothing to copy.
Their removal is not announced.

#### Copy mode skip leaves days with entries alone

With mode skip, a target day that already has day entries gets no copies and is listed in skippedDays.
Day and week lists are judged separately: a week entry does not occupy its day, week entries are not copied onto a date where a week entry already starts, and such a date is not listed in skippedDays.

#### A copy is all or nothing, of the plan as it was

Source and target may overlap: what is copied is the plan as it was before the copy.
If anything fails, the plan is unchanged.

#### A whole copy sends one notification

Whoever subscribes to new meal plan entries gets one notification for a whole copy, naming the number of entries and the first and last target day, not one per entry, and none if nothing was created or the copy failed.

### Single entries through the API

One entry of the plan is created, read, replaced or deleted by its number under /api/households/mealplans.

#### An entry needs a recipe or a title

An entry with neither a recipe nor a non-empty title is refused with 422; text alone is not enough.
An entry may have both a recipe and a title.

#### The recipe scale must be above zero

A recipe scale of 0 or below is refused with 422.
Fractions are accepted and there is no upper limit.

#### The server decides owner and position of a new entry

A new entry always belongs to the requester and their group, and its position is computed by the server.
The answer carries the number, user, household, position and recipe summary.

#### A change names the entry, group and user

The body of a change must contain id, groupId and userId besides the date, or it answers 422.
The values sent for these three never alter the entry's number, group or user.

#### Entries are deleted one at a time

The API deletes a single entry per call, by number.
Only a copy in replace mode removes several at once.

### Reading the plan

The plan is read as a paged list, as the list of today's meals, or one entry at a time, with each entry's recipe summary.

#### The plan list returns 50 entries per page

Without paging parameters the list holds the first 50 entries. perPage=-1 returns all of them and page=-1 the last page.

#### A chosen sort order is descending by default

The default order by date and position is ascending, and orderDirection=desc reverses it.
When the caller names orderBy without a direction, the order is descending.

#### Invalid filters and sort fields are refused

An invalid queryFilter or orderBy on the plan list answers 400.

#### A query filter narrows the date range

A queryFilter given to the plan list is applied together with start_date, end_date and the week entry choice; all of them must hold.

#### The plan list has no next or previous links

The answer of the plan list gives page, page size, total and page count, but its next and previous fields are always empty.

#### Today's meals come as a plain list

The call for today's meals takes no parameters and returns all of today's day entries as an array without paging, empty when nothing is planned.

### Order and copies of entries

Entries are arranged by hand with the reorder call and repeated on other days with the copy call.

#### A reorder names lists by date and week flag

The reorder body is an array of date, optional end date and entry ids.
A list may be given with no ids, which is how all its entries are moved into other given lists.

#### Reordering changes dates but not meal types

An entry moved to another list takes that list's date and becomes a day or week entry accordingly, keeping its meal type.
The given order wins over the order of meal types, and the lists are numbered from 0.

#### A stale reorder asks for a refresh

When the ids no longer match the lists, the 409 answer says that the meal plan entries changed and to refresh and try again.
This message is in English whatever the request's language.

#### A copy takes every member's entries

Entries of all members in the source days are copied, and the copies belong to the person who copied.
Later recipe history events for them carry that person's name.

#### Copying an empty stretch succeeds

A copy whose source days have no entries answers 201 with an empty created list.
In replace mode it still empties the target days.

#### The copy result is sorted

The created entries are listed by date, day entries before week entries, then by position. skippedDays is in date order and is empty in the other modes.

#### Replace keeps a week that began earlier

Replace removes week entries that start on a target day.
A week entry that started before the first target day stays, although it covers some of the target days.
