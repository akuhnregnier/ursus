# Recipe search and suggestions

## Rules

### Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
People complained about the same three dishes.

### The newest search or sort wins

In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.

### Reading and finding

Reading one recipe, and listing, filtering and searching the recipes of the group.

#### Reading one recipe

A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
To other groups it answers 404.

#### Listing recipes in pages and orders

The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
Without a search it is ordered by creation, newest first, unless another order is asked for.
A random order needs a seed and is the same for the same seed.
Ordering by rating uses the requester's own rating, else the recipe's.

#### Searching recipes

A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first.
On PostgreSQL it also finds near spellings.

#### Narrowing the list by organizers, foods, households or cookbook

The list is narrowed by categories, tags, tools, foods and households.
For each of the first four, one match is enough unless all are required.
A food also matches where it is only a substitute.
Asking for a cookbook applies the cookbook's filter instead of these.

### Paging, ordering and search parameters

The parameters of GET /api/recipes for pages, order, filters and search.

#### Ties are broken so pages don't overlap

Recipes that are equal in the requested order are further ordered by id when the list is paged.

Why: Databases may return tied rows in a different order for each page.

#### Page numbers and sizes

Pages hold 50 recipes unless perPage says otherwise. page -1 is the last page, any other page below 1 is the first, and a page past the end is empty.

#### Ordering by several fields

orderBy takes a comma-separated list, each field optionally with :asc or :desc; otherwise orderDirection applies, which is desc by default. orderByNullPosition puts empty values first or last.
An unknown field or direction answers 400.

#### Unknown organizer slugs are ignored

A category, tag, tool or household slug that matches nothing is dropped from the filter.
If none of the named slugs of one kind exists, the list is not narrowed by that kind at all.

#### The cookbook parameter

cookbook takes a cookbook's id or slug within the group, and an unknown one answers 404.
Its filter applies together with a queryFilter of the request.

#### One word of a search is enough

Without fuzzy matching, a recipe matches when any word of the search occurs in it.
A part in quotes is kept together, and a quoted search on PostgreSQL is not fuzzy.

#### Only the start of long texts is searched

Search looks at the first 255 characters of a recipe's name and of its description.

#### A requested order comes after relevance

With a search, orderBy only orders recipes that relevance leaves tied: whether the whole search occurs in the name, or on fuzzy search how close the name is.

### Recipe suggestions from foods and tools

GET /api/recipes/suggestions returns recipes of all households of the group that can be cooked with given foods and tools, each with its missing foods, substituted foods and missing tools.

#### Suggestion limits and defaults

At most limit recipes are returned, 10 by default.
Recipes missing more than maxMissingFoods or maxMissingTools, both 5 by default, are left out.
Ingredients without a linked food don't count.

#### Without foods or tools, what is on hand is used

When a request names neither foods nor tools, the household's foods on hand are the chosen foods, and a household with none gets an empty list.
With includeFoodsOnHand false nothing is matched and recipes are listed in the requested order.

#### Order of suggestions

Suggestions come with fewest missing tools first, then fewest missing foods, then most chosen foods used, then most covered by a substitute, and last by orderBy, newest first by default.
A recipe must use at least one chosen food, as written or through a substitute.

#### Substitutes cover missing foods

Unless includeSubstitutions is false, a food counts as present when a substitute named on the ingredient or on the food is chosen or on hand.
The answer names the substitute, preferring the ingredient's own.

### Browsing and searching recipes

The group's recipe list with search, filters and sorting, and the quick search in the header.

#### Old filter links keep working

Addresses with the older tags, categories, tools, foods or households parameters are converted into the current filter.

Why: So that old links and saved searches keep working.

#### The list follows search and filters

The list updates half a second after the search text, filters or order change.
Search text and filter are put into the address, so it can be shared; the order is not.

#### The last search comes back

Opening the recipe list without parameters restores the last search and filter.
Reset clears them and returns to newest first.

#### Sort choices

The list sorts by name, created (default, newest first), last made, rating, total time, updated or random, with a switch between ascending and descending.
Visitors are not offered last made, and a remembered last made order falls back to created for them.

#### Recipes without a total time go last

Sorting by total time puts recipes without one at the end in both directions.
Other orders put empty values first when ascending and last when descending.

#### More recipes load while scrolling

The list first loads 64 recipes and then 32 at a time.
Returning to the list reloads the pages seen and restores the scroll position.

#### Random opens one recipe

The Random button opens a random recipe among those matching the current search and filter.
It is disabled when the list is empty.

#### Quick search from the header

Pressing / outside a text field, or using the header search, opens a dialog with up to 20 matches ordered by name.
Arrow keys select, Enter opens the selected or first match, and closing clears the search.
