# Cookbooks and organizers

Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.

## A new cookbook that the product makes goes to the end

When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.

## A household has at most 30 cookbooks

A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.

## Organizers belong to the group

Categories, tags and tools belong to the whole group. Only whether a tool is on hand differs from household to household.

## Organizers and cookbooks are listed by name without regard to case or accents

A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents. People looked for Äpfel after Zucchini and made it a second time.

## Searching organizers ignores case and accents

Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème. People who typed on a phone found nothing and created a twin.

## Links made by the product use the id

A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug. Renaming changes the slug, and saved links stopped working.

## Reordering names every entry

A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing. A phone with an old list scrambled what somebody else had just arranged.

## A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once. Duplicates appear in the first week, and retagging them by hand annoyed people.

## A saved filter says what it can no longer find

A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has. A cookbook went empty and nobody could tell why.

## Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace. People lost years of tagging with one click.

Applies to: Recipes.

## Filters composed by the product name organizers by id

A query filter that the product composes itself, for a cookbook or a meal plan rule, names categories, tags and tools by their id (tags.id), never by name. Renaming a tag silently emptied what relied on it.

Applies to: Meal plan.

## A recipe count matches what opens

A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only. A tile saying 12 that opened 3 looked like lost recipes.

Applies to: Public access and the group's pages.

## Imports keep the group's spelling

When a new way of importing matches a category, tag or tool that the group already has, the stored name stays as it is, whatever case the source uses. An import that turned Dessert into DESSERT had to be cleaned up by hand.

Applies to: Getting recipes in.

## There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators. People had to learn each one and their saved filters could not be reused.

Applies to: the whole product.

## Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.

Applies to: the whole product.

## A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed. Half-done changes left people checking entry by entry.

Applies to: the whole product.

## A merge is announced like a deletion

Where subscribers are told that a kind of thing was deleted, every merge added for that kind tells them too, with the ids of the one that went and the one that stayed. Connected systems kept showing tags and labels that no longer existed.

Applies to: Foods, units and labels, Households.

## Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403. Reading them does not. Cookbooks do not need this permission.

Applies to: Categories, tags and tools.

### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes. The slug is unique within the group for its kind; other groups may use the same names. A tool also lists the households that own it.

### Creating and renaming an organizer

Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201. A name whose slug the group already has for that kind gets 409. Renaming changes the slug with the name.

Follows: Organizer: a category, tag or tool of a group.

### Looking up organizers and their recipes

The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes. /empty lists those on no recipe. /slug/{slug} answers with the organizer and its recipes, from all households of the group.

Follows: Organizer: a category, tag or tool of a group.

### Deleting an organizer keeps the recipes

Deleting a category, tag or tool takes it off every recipe; the recipes stay.

Follows: Organizer: a category, tag or tool of a group.

### Merging one organizer into another

POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first. The same id twice gets 400, an id the group does not have 404. Saved query filters that name the deleted one are not rewritten.

Follows: Organizer: a category, tag or tool of a group.

### Saving a recipe finds or creates its organizers in the group

When a recipe is saved, an organizer given by an id of the group is used. Otherwise it is found by name ignoring case, then by slug, within the group, and created if neither matches. An id or entry of another group is never attached.

Follows: Organizer: a category, tag or tool of a group.

### Import matches organizer names closely before creating them

When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian is not a match. Unmatched names are created only when that was requested, and are otherwise dropped.

Follows: Organizer: a category, tag or tool of a group.

### A tool records which households own it

householdsWithTool of a tool holds the slugs of the group's households that own it. Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.

Follows: Organizer: a category, tag or tool of a group.

### Visitors can read the organizers of a public group

Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them. For a private group the answer is 404.

Follows: Organizer: a category, tag or tool of a group.

## Cookbooks

Saved views of the group's recipes.

Builds on: Query filters.

### The group reads a cookbook, only its household changes it

Every member of the group can list and open the cookbooks of all its households and see their recipes. Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404. Nobody of another group can read it.

Applies to: Cookbooks.

### A cookbook stores a query filter, not recipes

A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read. What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.

Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates. The earlier per-organizer fields are deprecated in favor of it.

Applies to: Cookbooks.

### Cookbook: a named query filter over the group's recipes

A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter. It belongs to the household that made it, within its group; its slug is unique within the group.

### Saving a cookbook checks name and filter and sets the slug

Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422. The slug follows the name, whatever slug is sent; a taken one gets a number appended.

Follows: Cookbook: a named query filter over the group's recipes.

### Several cookbooks are updated at once to reorder them

PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.

Follows: Cookbook: a named query filter over the group's recipes.

### A cookbook shows the matching recipes of all households

GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all. A queryFilter of the request narrows them further; its category, tag, tool, food and household parameters are ignored. An unknown cookbook gets 404.

Follows: Cookbook: a named query filter over the group's recipes.

Builds on: Conditions on related entries count each record once.

### Visitors see public cookbooks and only public recipes in them

Under /api/explore/groups/{group} anyone sees a cookbook only if the group is not private, its household is not private and the cookbook is public; otherwise it is 404 or not listed. Its recipes are limited to public recipes of households that are not private.

Follows: Cookbook: a named query filter over the group's recipes.

### A cookbook can be downloaded as a PDF

GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.

Follows: Cookbook: a named query filter over the group's recipes.

## Query filters

The queryFilter that list requests accept and that cookbooks store.

### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations. Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared. A request naming another field gets 400.

Applies to: the whole product.

### Query filter: conditions joined by AND, OR and parentheses

A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses. A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case. Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take [a, b]. Quoted values may contain commas, brackets, parentheses and keywords.

### How filter values are compared

Text is compared ignoring case. NULL is matched with IS and IS NOT. Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.

Follows: Query filter: conditions joined by AND, OR and parentheses.

### Conditions on related entries count each record once

On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them. Each condition may be met by a different entry. A record appears once, so pages are full and totals right.

Follows: Query filter: conditions joined by AND, OR and parentheses.

### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400. A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

Follows: Query filter: conditions joined by AND, OR and parentheses.

### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's. An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

Follows: Query filter: conditions joined by AND, OR and parentheses.

## Changes to categories, tags and cookbooks are announced

Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers. Tools and merges publish none.

## Reading a query filter

How the text of a queryFilter is read: joining conditions, values, special cases and errors.

### AND does not bind tighter than OR

Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).

Applies to: Reading a query filter, Writing cookbooks.

### Values must fit the field's type

A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.

Applies to: Reading a query filter, Writing cookbooks.

### The parsed filter keeps $NOW as written

The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.

Why: The stored filter is relative to whenever it is read, so showing a fixed date would change its meaning.

Applies to: Reading cookbooks and their recipes, Reading a query filter.

### Operator words may be in any case

AND, OR and the word operators such as IN, LIKE or IS NOT are recognised in lower case as well as upper case.

### Some malformed filters answer 500

Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.

### A filter without a condition matches nothing

A queryFilter made only of spaces, of empty parentheses or of a single word with no operator gives an empty result, not an error. An empty string is treated as no filter and matches everything.

### Only double quotes surround a value

Double quotes around a value are removed before comparing; single quotes are part of the value, so name = 'apple' does not find Apple. An empty pair of quotes is kept as two quote characters.

### LIKE needs its own wildcards

LIKE and NOT LIKE compare the whole text, ignoring case, with % standing for any run of characters. Without a % it behaves as an exact match, so name LIKE "a" finds only a record named a.

### What counts as true

In a condition on a yes/no field, a value beginning with t or y, or the value 1, means true. Every other non-empty text means false and is not refused.

### List operators need brackets

IN, NOT IN and CONTAINS ALL without a bracketed list get 400, and so do IS and IS NOT with anything but NULL or NONE. An empty list [] counts as one empty value, not as no condition.

### Shifts of $NOW

The units of a $NOW shift are case-sensitive: m is months and M minutes. There is no unit for weeks, and a shift with a fraction, another unit or another sign than + or - gets 400.

### <> and NOT LIKE on related entries differ from NOT IN

On a relation such as tags, <> and NOT LIKE match a record that has at least one entry that differs, so a recipe without tags is left out and one tagged red and blue passes tags.name <> "red". NOT IN instead matches records with none of the values, including those without any entry.

### IS NULL does not find records without entries

A condition such as tags.name IS NULL looks for a related entry whose value is empty. It does not find recipes that have no tags at all.

### A rating of 0 counts as none

For a signed-in user, filtering or sorting recipes on rating ignores their own rating when it is 0 and uses the recipe's; a recipe rating of 0 is treated as having no rating.

## Paging, ordering and searching lists

The page, order and search parameters that the lists of organizers, cookbooks and recipes take.

### Lists are newest first by default

Without orderBy and without a search, lists of categories, tags, tools, cookbooks and recipes are ordered by creation time, newest first. Cookbooks are not ordered by their position unless the request asks for it.

Applies to: Paging, ordering and searching lists, Reading organizers, Reading cookbooks and their recipes.

### Ties are broken by id

Records that compare equal in the requested order are further ordered by their id, so that paging shows each of them once.

Why: Databases may return tied rows in a different order for each page.

Applies to: Paging, ordering and searching lists, Reading organizers, Reading cookbooks and their recipes.

### Fifty per page

The lists start at page 1 with 50 entries. perPage=-1 returns everything, and no upper limit is put on perPage. perPage=0 returns no entries but still the total.

### Out-of-range pages

page=-1 means the last page, and any other page below 1 is read as 1. A page past the end is returned empty with the true total.

### Ordering by several fields

orderBy takes fields separated by commas, each optionally followed by :asc or :desc; the others follow orderDirection, which is desc by default. orderByNullPosition puts empty values first or last. A direction or field that is not known gets 400.

### Ordering by a related field

A record with several related entries is placed by its lowest value when ascending and its highest when descending, and appears once. Text is ordered ignoring case.

### Random order needs a seed

orderBy=random requires paginationSeed, else the answer is 422. The same seed over the same matching records gives the same order, so pages do not overlap.

### next and previous links cannot be followed as they are

The next and previous links of a page lack the /api prefix and spell unset parameters as the text None. Requesting such a link under /api with those parameters is refused with 422.

### Searching organizers by name

search splits the text into words at spaces and punctuation and matches names containing any of them; quoted text stays one piece. Names containing the whole search come first. PostgreSQL matches unquoted searches fuzzily instead.

### Organizer search does not fold accents

On SQLite, searching categories, tags or tools for creme does not find Crème.

## Writing and removing organizers

What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.

### Organizer and cookbook names have no length limit

The names of categories, tags, tools and cookbooks, and cookbook descriptions, are not limited in length by these calls: names of 300 characters are accepted.

Applies to: Writing and removing organizers, Writing cookbooks.

### Names that differ only in case or accents collide

Whether two organizer names are the same is decided by their slug, so names that differ only in case, accents or punctuation cannot both exist for one kind in a group.

Applies to: Writing and removing organizers.

### Saved filters keep a deleted id

Deleting a category, tag or tool leaves cookbook filters as they are. A condition that names the deleted id stays in the filter and no recipe has it any more.

Applies to: Writing and removing organizers, Reading cookbooks and their recipes.

### Empty names differ by kind

An empty category or tag name is refused with 400. A tool with an empty name is accepted and saved.

### Spaces around names

Spaces around the name of a category or tag are removed when it is saved. A tool's name is stored exactly as sent.

### Names without letters or digits

A name such as !!! is accepted and gets an empty slug. The next such name of the same kind in the group is refused as already existing, with 409.

### Renaming a tag to a taken name answers 500

Renaming a category or tool to a name whose slug another one has gets 409. The same with a tag fails with 500, and so does renaming a tag id that does not exist.

### Unknown ids when changing or deleting

For an id the group does not have, changing or deleting a category or tool answers 404. Deleting a tag answers 400.

### What deleting returns

Deleting a tool returns the deleted tool. Deleting a category or a tag answers 200 with an empty (null) body.

### A merge keeps the target

A merge returns the target organizer with its own name and slug and its recipe count after the move.

### Merging tools drops the source's owners

When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.

### onHand is ignored

The older onHand flag sent with a tool has no effect; which households own a tool is set through householdsWithTool.

### Announcements name the organizer

The message announcing a created or renamed category or tag carries its name and a link to its recipes page; the one for a deletion carries the name only. It goes to the whole group, not one household.

## Reading organizers

What the calls that list and open categories, tags and tools return, signed in or as a visitor.

### Recipe counts include every recipe

The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.

Applies to: Reading organizers.

### Organizer ids must be version 4

An id in the address of a category, tag or tool call that is not a version 4 UUID is refused with 422.

Applies to: Reading organizers, Writing and removing organizers.

### Recipe counts cannot be sorted or filtered

orderBy or queryFilter on the recipe count of a category, tag or tool gets 400.

### The empty lists are not paged

The /empty calls of categories, tags and tools return a plain list of all organizers on no recipe, with no paging or search.

### Opening by id differs by kind

Opening a tag by its id also returns its recipes; opening a category or tool by id returns only the organizer. An id the group does not have gets 404.

### Unknown slugs

Asking /slug/{slug} for a category the group does not have answers 404. For an unknown tag or tool slug the request fails with 500.

### Visitors open organizers by id only

The public organizer calls of a group open a single category, tag or tool by id, without its recipes; there is no lookup by slug.

### Visitor category paging links to tags

In the public list of categories, the next and previous links point to the tags list.

## Writing cookbooks

What the calls that create, change, reorder and delete cookbooks accept, store and announce.

### A cookbook update replaces all fields

Changing a cookbook with PUT, alone or in a list, replaces it: a field left out goes back to its default, so the description and filter are emptied, position becomes 1 and public off.

Applies to: Writing cookbooks.

### An update cannot move a cookbook

Group or household ids sent when changing a cookbook do not move it; it stays where it was.

Applies to: Writing cookbooks.

### Cookbook defaults

A new cookbook needs only a name. Description and query filter are empty, position is 1 and public is off; public sent as null counts as off. The position is not checked, negative numbers included.

### Numbered slugs for equal names

Cookbooks of a group may share a name, also across households: the slugs become soup, soup-1, soup-2 and so on. After ten with the same slug base (up to -9), the next is refused with 400.

### A numbered slug survives an update

When a cookbook is updated with its current numbered slug and an unchanged name, the slug is kept. Sent without a slug, it is worked out from the name again.

### A failed reorder is partly saved

The cookbooks of a list update are saved one by one. When a later one is not found (404), the ones before it stay changed.

### One announcement for a list update

A list update announces the changed cookbooks together, once for each household, with their ids and no message text. An empty list answers an empty list and announces nothing.

### Changing and deleting take the id

A cookbook can be opened by id or slug, but is changed and deleted by id only: PUT with a slug fails with 500 and DELETE with a slug with 400.

### Deleting a cookbook

Deleting a cookbook removes only the cookbook, not its recipes, returns it and announces the deletion with its name. An id the household does not have gets 404.

## Reading cookbooks and their recipes

What the calls that list and open cookbooks return, and how recipes are narrowed with them or with organizers.

### Stored filters are not rechecked on reading

A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.

Why: Reading does not change the filter, so it must not fail on one stored earlier.

Applies to: Reading cookbooks and their recipes.

### Old organizer selections became filters

On upgrade, the categories, tags and tools a cookbook used to select were written into its query filter, with CONTAINS ALL where all were required and IN otherwise. The old stored selections were later deleted and are not read.

Why: The query filter is what everything reads; the leftover rows were dead data still pointing at organizers.

Applies to: Reading cookbooks and their recipes, Writing cookbooks.

### What a cookbook carries

A returned cookbook includes the stored filter text, the filter split into its conditions and the id and name of its household.

### A slug that looks like an id

When a cookbook is opened, a value in the form of a UUID is always looked up as an id, never as a slug.

### Organizer parameters take ids or slugs

The categories, tags and tools parameters of the recipe list accept ids or slugs, several of each. Different kinds must all be satisfied.

### Unknown organizer slugs are ignored

A slug in the categories, tags or tools parameters that the group does not have is dropped. When none of the given slugs exists, that parameter narrows nothing and all recipes come back.

### Name of the cookbook PDF

The downloaded PDF of a cookbook is named after its slug.

## Organizer pages in the web app

Signed-in members browse their group's categories, tags and tools on a page for each kind, reached from the Organizers menu in the sidebar, and can create, rename and delete them there.

### Organizer and cookbook management pages are for the own group

The Cookbooks page and the category, tag and tool pages open only for a signed-in member of the group in the address; anyone else is sent to the start page. The sidebar shows the Cookbooks link and the Organizers menu only in the own group.

Applies to: Organizer pages in the web app, Managing cookbooks.

### Organizers are grouped by first letter

The entries of an organizer page are sorted by name and grouped under the upper-cased first letter.

### Organizer pages search names loosely

The search field, focused when the page opens, filters the entries by name and tolerates small typos. The search text is kept in the page address as q.

### Clicking an organizer shows its recipes

Clicking a category, tag or tool opens the group's recipe list filtered to it.

### Edit and delete are offered without checking permission

Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whose changes the server refuses.

### On Hand is not saved when a tool is created in the dialog

The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.

### Editing a tool sets whether your household has it

The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.

## Picking organizers on recipes

Fields in which people choose categories, tags, tools and other entries by typing, used in the recipe editor, bulk actions and filters.

### Visitors' organizer choices come from the public lists

For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools, foods, labels and households.

Applies to: Picking organizers on recipes, Filtering recipe lists in the web app.

### Organizer and cookbook lists are loaded whole, by name

The app loads categories, tags, tools and cookbooks all at once, ordered by name, and keeps them while it is used. One created in the app is added at the end of the loaded list; after a change or a deletion the list is loaded again.

Applies to: Organizer pages in the web app, Picking organizers on recipes, Organizer tables in data management, Opening cookbooks.

### Deleting organizers and cookbooks asks first

The web app deletes a category, tag, tool or cookbook on request only after a confirmation, which shows the name, or the list of names for several at once. Cancelling a new cookbook is the exception and removes it without asking.

Applies to: Organizer pages in the web app, Organizer tables in data management, Managing cookbooks.

### Logging out empties the cached lists

Logging out discards the organizer and cookbook lists the app had loaded, even when the logout call to the server fails.

Why: So that data does not leak from one user to the next in the same browser.

Applies to: Picking organizers on recipes, Organizer pages in the web app, Opening cookbooks.

### Enter creates an organizer that does not exist

Where creating is allowed, as in the recipe editor, pressing Enter on a text that equals no existing name, ignoring case, creates that organizer and picks it. With nothing to show, the field says that Enter creates one.

### Filters never create organizers

Inside query filters the picker offers only existing entries, with no way to create one.

### A chip on a recipe leads to the filtered list

Clicking a category or tag on a recipe page or in the recipe data table opens the recipe list filtered to it.

## Organizer tables in data management

Data management has a table each for categories, tags and tools, for upkeep such as editing, combining, bulk deletion and export.

### Data management is for organizers only

The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the start page.

### Columns of the organizer tables

The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen. The table can be exported.

### Creating and editing in the table

Create and edit dialogs require a name. For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.

Builds on: On Hand is not saved when a tool is created in the dialog.

### The edit dialog lists the organizer's recipes

Below the fields, the recipes using the organizer are listed alphabetically, 10 to a page, each linking to the recipe, with Previous and Next when there are more. The dialog opens without waiting for them, and shows no list when there are none.

### A failed recipe page can be retried

If a page of recipes cannot be loaded, the dialog keeps the page shown, says the recipes failed to load and offers Retry. If recipes were unlinked meanwhile and the page no longer exists, the last existing one is loaded.

### Combining two organizers

Combine asks for a source and a target and, once two different ones are chosen, states which is merged into which. Confirming with a missing or identical choice does nothing.

### Delete Unused shows what it will delete

Delete Unused lists the organizers on no recipe: the count, the first 10 names and how many more there are, with a warning that it cannot be undone. With none it only says that there are no unused ones.

## Managing cookbooks

The Cookbooks page and its editor, where members create, edit, order and delete their household's cookbooks.

### The page lists only your household's cookbooks

The Cookbooks page lists the cookbooks of the user's own household in their position order, each with an edit button.

### A new cookbook exists as soon as Create is pressed

Pressing Create saves a cookbook at once, named after the household, as in 'Family Cookbook 3' (the number is the household's count plus one), and then opens it for editing. The button is offered to every member.

### An abandoned new cookbook is removed

Cancelling the create dialog deletes the just-created cookbook. Leaving the page or closing the tab while it still has no filter also attempts to delete it.

Builds on: A new cookbook exists as soon as Create is pressed.

### What the cookbook editor offers

The editor has a name, a description, the filter builder and a Public Cookbook switch, with a help note that public cookbooks can be shared with people without an account and appear on the group's page.

### Saving needs a name and a filter

On the Cookbooks page, Save is disabled while the name is blank or the filter is empty or incomplete. Pressing Enter in the dialog does not submit it.

### Cancelling an edit on the Cookbooks page discards it

The dialog edits a copy of the cookbook, so closing it without saving leaves the list as it was.

### Cookbooks are reordered by dragging

Dragging a cookbook by its handle, after a short press on touch screens, saves the new order immediately and renumbers the household's positions from zero.

### Other households' cookbooks can be hidden

A checkbox on the page, off by default, leaves only the own household's cookbooks in the sidebar.

## Opening cookbooks

The sidebar entries for cookbooks and the page that shows one cookbook with its recipes.

### Own cookbooks come first in the sidebar

The sidebar lists the own household's cookbooks directly, by position. Those of each other household are folded under its name, and these groups are ordered alphabetically.

### Who sees Edit and Download on a cookbook

Members of the group see a button to download the cookbook as a PDF; Edit appears only for members of its household. Visitors see neither.

### Preparing a PDF is shown

While the PDF is prepared the button and a notice say so and further clicks are ignored. The file is named after the cookbook's slug.

### Saving from the cookbook page reloads it

After saving an edit, a changed name takes the user to the new address; otherwise the page reloads so that the recipes match the new filter. Save here is disabled only without a filter.

### Cancelling on the cookbook page leaves typed changes visible

The page's edit dialog works on the shown cookbook itself, so a name or description typed and then cancelled stays on screen until the page is loaded again, without being saved.

## Query filter builder

The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.

### A filter that is not complete cannot be saved

While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.

Why: The builder hands on a filter only when every row can be written into it.

Applies to: Query filter builder, Managing cookbooks, Filtering recipe lists in the web app.

### Building a filter row by row

A new filter starts with one row on categories. Add Field appends rows, joined by AND unless OR is chosen; rows can be dragged into another order, and the last remaining row cannot be deleted.

### Operators depend on the field

Organizers, households and users offer is one of (the default), is not one of and contains all of. Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.

### Starting values of rows

A date row starts at today, last made at 30 days ago and total time at 30 minutes. Choosing a field of another type clears the row's value.

### How values are entered

Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5. Has a value and has no value show no input.

### A rating of zero cannot be filtered for

A rating row left at or set to 0 counts as not filled in, so the filter is not complete.

### Parentheses are an advanced option

Show advanced adds up to three opening and closing parentheses to each row. It is on when a saved filter has any, and switching it off leaves them out of the filter.

### A saved filter that cannot be shown starts over

If a stored filter has an unknown field or an unreadable number or date, the builder shows one blank row instead, without a message.

### Deleted entries vanish from the picker but not the filter

An id in a saved filter that matches no existing entry is not shown in the builder, yet stays in the filter until the user changes that row's selection.

### Saved meal plan rules show their filter in words

A meal plan rule not being edited lists its filter line by line with field names, operator wording and entry names; an id that matches no entry is shown as is.

## Filtering recipe lists in the web app

The search box, sort menu and filter chips with which people narrow recipe lists.

### Visitors are not offered sorting by last made

Outside their own group people see no Last Made entry in the sort menus of recipe lists. A remembered Last Made sort is replaced there by date created.

Applies to: Filtering recipe lists in the web app, Opening cookbooks.

### View choices for this area are remembered in the browser

The recipe list's sort, its last search, hiding other households' cookbooks and the recipe finder's filter are stored in the browser, not in the user's account. They do not follow the user to another device.

Applies to: Filtering recipe lists in the web app, Managing cookbooks.

### Recipe filters offer one shared list of fields

Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated. A page leaves a field out only where it already covers it in a way that would conflict.

Why: A field added once shows up everywhere.

Applies to: Query filter builder, Filtering recipe lists in the web app, Managing cookbooks.

### Visitors are not offered filters by person

Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.

Why: Users are private, so only members of the group can filter by them.

Applies to: Filtering recipe lists in the web app, Query filter builder.

### Old filter addresses still work

Addresses with separate categories, tags, tools, foods or households parameters, with their require-all flags, are turned into the equivalent query filter.

Why: So that old links and saved searches keep working.

Applies to: Filtering recipe lists in the web app, Organizer pages in the web app.

### The recipe finder has no tool filter

The finder's filter chips and advanced builder leave tools out; tools are chosen with the finder's own picker.

Why: The picker works with a maximum of missing tools, and a second tool filter would contradict it.

Applies to: Filtering recipe lists in the web app.

### One chip per field

Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one. Picking a field adds a chip and opens it, and picking it again opens the existing chip.

### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones. A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are. On phones it opens as a bottom sheet.

### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows. Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles. Changes apply after half a second, and Reset clears search, filters and sort.

### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search. A filter in the address that cannot be read is dropped.

### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others. If the filter was a custom one, it is replaced entirely.
