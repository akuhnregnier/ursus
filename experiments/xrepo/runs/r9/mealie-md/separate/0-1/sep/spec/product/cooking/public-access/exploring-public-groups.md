# Public groups

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

### Explore a public group

Read-only addresses under /api/explore/groups/{group} that need no sign-in.

#### A private or unknown group cannot be explored

Every explore address takes the group by slug or id.
For a group that is private or does not exist the answer is 404.

#### Visitors see the public households

A visitor lists the households of a public group that are not private, and reads one by its slug.
A private household is not listed and answers 404.

#### Visitors see the public recipes of all public households

A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
Any other recipe is left out of lists and answers 404.

#### Suggestions for visitors use only public recipes

A visitor who names foods and tools gets recipe suggestions from the publicly visible recipes only.

#### Visitors cannot sort or filter by when a recipe was last made

A public recipe list or suggestion whose own sort or filter uses lastMade answers 400, since it is a household's knowledge.
A public cookbook whose filter uses it still works, judged by the cookbook's household.

#### Visitors see the public cookbooks

A visitor lists the publicly visible cookbooks of the group and reads one by id or slug.
Any other cookbook answers 404.

#### A public cookbook shows visitors only public recipes

Asked for the recipes of a publicly visible cookbook, a visitor gets the recipes that match the cookbook's filter and are publicly visible, from any household of the group.
A cookbook that is not publicly visible answers 404.

#### Visitors list and read organizers, foods and labels

A visitor lists and searches the categories, tags, tools, foods and labels of a public group and reads one by id.
Those of another group are neither listed nor found.

### Paging, ordering and searching public lists

The lists under /api/explore take paging, ordering, filtering and search parameters, and their entries can be read one at a time.

#### Lists are paged with page and perPage

Public and group self-service lists give page 1 with 50 entries unless asked otherwise, together with the total number of entries and pages. perPage=-1 returns everything, page=-1 the last page, and a page below 1 counts as 1.
There is no upper bound on perPage.

#### Lists are newest first by default

Without orderBy and without a search, a list is ordered by creation time, newest first.
This also holds for public cookbooks, which are not listed by their position unless that order is asked for.

#### Search relevance outranks the requested order

With a search, results are ordered by how well they match, and an orderBy only decides between equally ranked ones.

#### A search matches any of its words

A search is split at spaces and punctuation and an entry matching any one word is found; words in quotes stay together as one phrase.
On PostgreSQL an unquoted search matches near spellings instead, and a quoted one does not.

#### Organizers, foods and labels are read by id only

A single public category, tag, tool, food or label is addressed by its id; anything that is not a UUID, a slug included, answers 422.

#### Groups, households and cookbooks take slug or id

The group in an explore address, a household read by a visitor or a member, and a public cookbook can each be named by slug or by id.

#### Explore answers members like visitors

The explore addresses do not look at who is signed in: a member of the group gets exactly what a visitor gets, and nothing at all from a private group.

Why: The explore addresses are the public view; members read their group through the signed-in addresses.

#### Several order fields can be given

orderBy takes a comma-separated list, and each field may carry its own direction as field:asc or field:desc; the others take orderDirection, which is descending by default.
An unknown or unsortable field answers 400.

#### A random order without a seed is refused

On the explore lists, orderBy=random without paginationSeed answers 422.
The same seed gives the same order, so pages of one random order do not overlap.

#### What the public searches look at

The public search of categories, tags, tools and labels looks in the name only.
The search of foods looks in name and plural name and ignores accents.

#### Searching public cookbooks fails

The public cookbook list accepts a search parameter, but cookbooks have no searchable field: a non-empty search ends in a server error instead of a result.

#### Next and previous links carry unset parameters as None

Outside the recipe list, the next and previous links of public lists, and of the member and household lists, write parameters that were not given as the text None, such as orderByNullPosition=None.
Following such a link unchanged is refused with 422.

#### Next and previous links drop the search

The next and previous links of the public food, label, organizer and cookbook lists do not repeat the search term.
The links of the public recipe list repeat every parameter of the request.

#### Paging links start below /api

The next and previous links are paths such as /explore/groups/{group slug}/recipes or /groups/members, without host and without the /api prefix.
The explore links name the group by its slug, also when the request named it by id.

#### Category paging links point to tags

The next and previous links of the public category list lead to the public tag list.

#### Public households come with their preferences

A visitor who lists or reads public households gets each one's id, name, slug, group id and all of its preferences.
Members and webhooks are not included, and the list has no search.

### Filtering the public recipe list

The parameters with which a visitor narrows the recipes of a public group.

#### A public recipe is read by its slug

GET /api/explore/groups/{group}/recipes/{slug} finds a recipe by slug only; its id answers 404.

#### Filtering by organizers, foods and households

The public recipe list takes categories, tags, tools and households as ids or slugs and foods as ids, each repeatable.
Different kinds must all be met.

#### One of several values is enough by default

Of several categories, tags, tools or foods a recipe needs only one, unless requireAllCategories, requireAllTags, requireAllTools or requireAllFoods is set to true.

#### Unknown slugs are ignored

A category, tag, tool or household slug that matches nothing is dropped from the filter.
If no value of that kind is left, the list is not narrowed by that kind at all instead of being empty.

#### The food filter includes substitutes

Filtering by a food also finds recipes whose ingredients name it only as a substitute.

#### A cookbook parameter replaces the organizer filters

With cookbook={id or slug} the public recipe list applies the cookbook's filter and ignores the category, tag, tool, food and household parameters; queryFilter and search still narrow it.
A cookbook that is unknown or not public answers 404.

#### The public list gives recipe summaries

The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps and comments.

### Recipe suggestions for visitors

GET /api/explore/groups/{group}/recipes/suggestions ranks public recipes by the foods and tools a visitor names.

#### Defaults and limits of suggestions

Suggestions return at most limit recipes, 10 by default, in one answer without pages. maxMissingFoods and maxMissingTools are both 5 by default.

#### Named foods must be used

When foods are named, each suggested recipe uses at least one of them, directly or through a substitute, and misses no more foods than allowed.
Ingredients that are not linked to a food do not count as missing.

#### How suggestions are ranked

When tools are named, recipes missing fewer of them come first.
Then come those missing fewer foods, then those using more of the named foods, then more of them through substitutes.
The requested order, newest first by default, decides the rest.

#### Substitutes count unless switched off

With includeSubstitutions, on by default, a food that a named food can replace is not counted as missing and is reported with the substitute.
A substitution written on the recipe's ingredient goes before the food's own, and one that is only a note never counts.

#### Without foods and tools all public recipes qualify

A visitor who names neither foods nor tools gets public recipes in the requested order with nothing listed as missing.
There is no household behind a visitor, so the on-hand switches change nothing.
