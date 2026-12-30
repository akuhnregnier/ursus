# Filtering lists with query filters

## Rules

### A saved filter says what it can no longer find

A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
A cookbook went empty and nobody could tell why.

### Query filters

The queryFilter that list requests accept and that cookbooks store.

#### Query filter: conditions joined by AND, OR and parentheses

A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
Quoted values may contain commas, brackets, parentheses and keywords.

#### How filter values are compared

Text is compared ignoring case.
NULL is matched with IS and IS NOT.
Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.

#### Conditions on related entries count each record once

On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
Each condition may be met by a different entry.
A record appears once, so pages are full and totals right.

#### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

#### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

### Reading a query filter

How the text of a queryFilter is read: joining conditions, values, special cases and errors.

#### AND does not bind tighter than OR

Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).

#### Values must fit the field's type

A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.

#### The parsed filter keeps $NOW as written

The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.

Why: The stored filter is relative to whenever it is read, so showing a fixed date would change its meaning.

#### Operator words may be in any case

AND, OR and the word operators such as IN, LIKE or IS NOT are recognised in lower case as well as upper case.

#### Some malformed filters answer 500

Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.

#### A filter without a condition matches nothing

A queryFilter made only of spaces, of empty parentheses or of a single word with no operator gives an empty result, not an error.
An empty string is treated as no filter and matches everything.

#### Only double quotes surround a value

Double quotes around a value are removed before comparing; single quotes are part of the value, so name = 'apple' does not find Apple.
An empty pair of quotes is kept as two quote characters.

#### LIKE needs its own wildcards

LIKE and NOT LIKE compare the whole text, ignoring case, with % standing for any run of characters.
Without a % it behaves as an exact match, so name LIKE "a" finds only a record named a.

#### What counts as true

In a condition on a yes/no field, a value beginning with t or y, or the value 1, means true.
Every other non-empty text means false and is not refused.

#### List operators need brackets

IN, NOT IN and CONTAINS ALL without a bracketed list get 400, and so do IS and IS NOT with anything but NULL or NONE.
An empty list [] counts as one empty value, not as no condition.

#### Shifts of $NOW

The units of a $NOW shift are case-sensitive: m is months and M minutes.
There is no unit for weeks, and a shift with a fraction, another unit or another sign than + or - gets 400.

#### Not equal and NOT LIKE on related entries differ from NOT IN

On a relation such as tags, <> and NOT LIKE match a record that has at least one entry that differs, so a recipe without tags is left out and one tagged red and blue passes tags.name <> "red".
NOT IN instead matches records with none of the values, including those without any entry.

#### IS NULL does not find records without entries

A condition such as tags.name IS NULL looks for a related entry whose value is empty.
It does not find recipes that have no tags at all.

#### A rating of 0 counts as none

For a signed-in user, filtering or sorting recipes on rating ignores their own rating when it is 0 and uses the recipe's; a recipe rating of 0 is treated as having no rating.

### Paging, ordering and searching lists

The page, order and search parameters that the lists of organizers, cookbooks and recipes take.

#### Lists are newest first by default

Without orderBy and without a search, lists of categories, tags, tools, cookbooks and recipes are ordered by creation time, newest first.
Cookbooks are not ordered by their position unless the request asks for it.

#### Ties are broken by id

Records that compare equal in the requested order are further ordered by their id, so that paging shows each of them once.

Why: Databases may return tied rows in a different order for each page.

#### Fifty per page

The lists start at page 1 with 50 entries. perPage=-1 returns everything, and no upper limit is put on perPage. perPage=0 returns no entries but still the total.

#### Out-of-range pages

page=-1 means the last page, and any other page below 1 is read as 1.
A page past the end is returned empty with the true total.

#### Ordering by several fields

orderBy takes fields separated by commas, each optionally followed by :asc or :desc; the others follow orderDirection, which is desc by default. orderByNullPosition puts empty values first or last.
A direction or field that is not known gets 400.

#### Ordering by a related field

A record with several related entries is placed by its lowest value when ascending and its highest when descending, and appears once.
Text is ordered ignoring case.

#### Random order needs a seed

orderBy=random requires paginationSeed, else the answer is 422.
The same seed over the same matching records gives the same order, so pages do not overlap.

#### next and previous links cannot be followed as they are

The next and previous links of a page lack the /api prefix and spell unset parameters as the text None.
Requesting such a link under /api with those parameters is refused with 422.

#### Searching organizers by name

search splits the text into words at spaces and punctuation and matches names containing any of them; quoted text stays one piece.
Names containing the whole search come first.
PostgreSQL matches unquoted searches fuzzily instead.

#### Organizer search does not fold accents

On SQLite, searching categories, tags or tools for creme does not find Crème.

### Query filter builder

The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.

#### A filter that is not complete cannot be saved

While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.

Why: The builder hands on a filter only when every row can be written into it.

#### Building a filter row by row

A new filter starts with one row on categories.
Add Field appends rows, joined by AND unless OR is chosen; rows can be dragged into another order, and the last remaining row cannot be deleted.

#### Operators depend on the field

Organizers, households and users offer is one of (the default), is not one of and contains all of.
Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.

#### Starting values of rows

A date row starts at today, last made at 30 days ago and total time at 30 minutes.
Choosing a field of another type clears the row's value.

#### How values are entered

Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
Has a value and has no value show no input.

#### A rating of zero cannot be filtered for

A rating row left at or set to 0 counts as not filled in, so the filter is not complete.

#### Parentheses are an advanced option

Show advanced adds up to three opening and closing parentheses to each row.
It is on when a saved filter has any, and switching it off leaves them out of the filter.

#### A saved filter that cannot be shown starts over

If a stored filter has an unknown field or an unreadable number or date, the builder shows one blank row instead, without a message.

#### Deleted entries vanish from the picker but not the filter

An id in a saved filter that matches no existing entry is not shown in the builder, yet stays in the filter until the user changes that row's selection.

#### Saved meal plan rules show their filter in words

A meal plan rule not being edited lists its filter line by line with field names, operator wording and entry names; an id that matches no entry is shown as is.

### Filtering recipe lists in the web app

The search box, sort menu and filter chips with which people narrow recipe lists.

#### Visitors are not offered sorting by last made

Outside their own group people see no Last Made entry in the sort menus of recipe lists.
A remembered Last Made sort is replaced there by date created.

#### View choices for this area are remembered in the browser

The recipe list's sort, its last search, hiding other households' cookbooks and the recipe finder's filter are stored in the browser, not in the user's account.
They do not follow the user to another device.

#### Recipe filters offer one shared list of fields

Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
A page leaves a field out only where it already covers it in a way that would conflict.

#### Visitors are not offered filters by person

Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.

Why: Users are private, so only members of the group can filter by them.

#### Old filter addresses still work

Addresses with separate categories, tags, tools, foods or households parameters, with their require-all flags, are turned into the equivalent query filter.

Why: So that old links and saved searches keep working.

#### The recipe finder has no tool filter

The finder's filter chips and advanced builder leave tools out; tools are chosen with the finder's own picker.

Why: The picker works with a maximum of missing tools, and a second tool filter would contradict it.

#### One chip per field

Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

#### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

#### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

#### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

#### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

#### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
If the filter was a custom one, it is replaced entirely.
