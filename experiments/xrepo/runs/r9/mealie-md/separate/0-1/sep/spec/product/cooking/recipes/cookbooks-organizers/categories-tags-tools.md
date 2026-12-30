# Organizers: categories, tags and tools

## Rules

### Organizers belong to the group

Categories, tags and tools belong to the whole group.
Only whether a tool is on hand differs from household to household.

### A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
Duplicates appear in the first week, and retagging them by hand annoyed people.

### Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

#### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
Reading them does not.
Cookbooks do not need this permission.

#### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
The slug is unique within the group for its kind; other groups may use the same names.
A tool also lists the households that own it.

#### Creating and renaming an organizer

Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
A name whose slug the group already has for that kind gets 409.
Renaming changes the slug with the name.

#### Looking up organizers and their recipes

The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes.
/empty lists those on no recipe.
/slug/{slug} answers with the organizer and its recipes, from all households of the group.

#### Deleting an organizer keeps the recipes

Deleting a category, tag or tool takes it off every recipe; the recipes stay.

#### Merging one organizer into another

POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
The same id twice gets 400, an id the group does not have 404.
Saved query filters that name the deleted one are not rewritten.

#### Saving a recipe finds or creates its organizers in the group

When a recipe is saved, an organizer given by an id of the group is used.
Otherwise it is found by name ignoring case, then by slug, within the group, and created if neither matches.
An id or entry of another group is never attached.

#### Import matches organizer names closely before creating them

When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian is not a match.
Unmatched names are created only when that was requested, and are otherwise dropped.

#### A tool records which households own it

householdsWithTool of a tool holds the slugs of the group's households that own it.
Writing a tool replaces that list, so leaving it out empties it; slugs that are no household of the group are ignored.

#### Visitors can read the organizers of a public group

Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
For a private group the answer is 404.

### Writing and removing organizers

What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.

#### Organizer and cookbook names have no length limit

The names of categories, tags, tools and cookbooks, and cookbook descriptions, are not limited in length by these calls: names of 300 characters are accepted.

#### Names that differ only in case or accents collide

Whether two organizer names are the same is decided by their slug, so names that differ only in case, accents or punctuation cannot both exist for one kind in a group.

#### Saved filters keep a deleted id

Deleting a category, tag or tool leaves cookbook filters as they are.
A condition that names the deleted id stays in the filter and no recipe has it any more.

#### Empty names differ by kind

An empty category or tag name is refused with 400.
A tool with an empty name is accepted and saved.

#### Spaces around names

Spaces around the name of a category or tag are removed when it is saved.
A tool's name is stored exactly as sent.

#### Names without letters or digits

A name such as !!! is accepted and gets an empty slug.
The next such name of the same kind in the group is refused as already existing, with 409.

#### Renaming a tag to a taken name answers 500

Renaming a category or tool to a name whose slug another one has gets 409.
The same with a tag fails with 500, and so does renaming a tag id that does not exist.

#### Unknown ids when changing or deleting

For an id the group does not have, changing or deleting a category or tool answers 404.
Deleting a tag answers 400.

#### What deleting returns

Deleting a tool returns the deleted tool.
Deleting a category or a tag answers 200 with an empty (null) body.

#### A merge keeps the target

A merge returns the target organizer with its own name and slug and its recipe count after the move.

#### Merging tools drops the source's owners

When one tool is merged into another, the households that owned the first are not added to the target; only the recipes move.

#### onHand is ignored

The older onHand flag sent with a tool has no effect; which households own a tool is set through householdsWithTool.

#### Announcements name the organizer

The message announcing a created or renamed category or tag carries its name and a link to its recipes page; the one for a deletion carries the name only.
It goes to the whole group, not one household.

### Reading organizers

What the calls that list and open categories, tags and tools return, signed in or as a visitor.

#### Recipe counts include every recipe

The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.

#### Organizer ids must be version 4

An id in the address of a category, tag or tool call that is not a version 4 UUID is refused with 422.

#### Recipe counts cannot be sorted or filtered

orderBy or queryFilter on the recipe count of a category, tag or tool gets 400.

#### The empty lists are not paged

The /empty calls of categories, tags and tools return a plain list of all organizers on no recipe, with no paging or search.

#### Opening by id differs by kind

Opening a tag by its id also returns its recipes; opening a category or tool by id returns only the organizer.
An id the group does not have gets 404.

#### Unknown slugs

Asking /slug/{slug} for a category the group does not have answers 404.
For an unknown tag or tool slug the request fails with 500.

#### Visitors open organizers by id only

The public organizer calls of a group open a single category, tag or tool by id, without its recipes; there is no lookup by slug.

#### Visitor category paging links to tags

In the public list of categories, the next and previous links point to the tags list.

### Organizer pages in the web app

Signed-in members browse their group's categories, tags and tools on a page for each kind, reached from the Organizers menu in the sidebar, and can create, rename and delete them there.

#### Organizer and cookbook management pages are for the own group

The Cookbooks page and the category, tag and tool pages open only for a signed-in member of the group in the address; anyone else is sent to the start page.
The sidebar shows the Cookbooks link and the Organizers menu only in the own group.

#### Organizers are grouped by first letter

The entries of an organizer page are sorted by name and grouped under the upper-cased first letter.

#### Organizer pages search names loosely

The search field, focused when the page opens, filters the entries by name and tolerates small typos.
The search text is kept in the page address as q.

#### Clicking an organizer shows its recipes

Clicking a category, tag or tool opens the group's recipe list filtered to it.

#### Edit and delete are offered without checking permission

Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whose changes the server refuses.

#### On Hand is not saved when a tool is created in the dialog

The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.

#### Editing a tool sets whether your household has it

The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.

### Picking organizers on recipes

Fields in which people choose categories, tags, tools and other entries by typing, used in the recipe editor, bulk actions and filters.

#### Visitors' organizer choices come from the public lists

For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools, foods, labels and households.

#### Organizer and cookbook lists are loaded whole, by name

The app loads categories, tags, tools and cookbooks all at once, ordered by name, and keeps them while it is used.
One created in the app is added at the end of the loaded list; after a change or a deletion the list is loaded again.

#### Deleting organizers and cookbooks asks first

The web app deletes a category, tag, tool or cookbook on request only after a confirmation, which shows the name, or the list of names for several at once.
Cancelling a new cookbook is the exception and removes it without asking.

#### Logging out empties the cached lists

Logging out discards the organizer and cookbook lists the app had loaded, even when the logout call to the server fails.

Why: So that data does not leak from one user to the next in the same browser.

#### Enter creates an organizer that does not exist

Where creating is allowed, as in the recipe editor, pressing Enter on a text that equals no existing name, ignoring case, creates that organizer and picks it.
With nothing to show, the field says that Enter creates one.

#### Filters never create organizers

Inside query filters the picker offers only existing entries, with no way to create one.

#### A chip on a recipe leads to the filtered list

Clicking a category or tag on a recipe page or in the recipe data table opens the recipe list filtered to it.

### Organizer tables in data management

Data management has a table each for categories, tags and tools, for upkeep such as editing, combining, bulk deletion and export.

#### Data management is for organizers only

The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the start page.

#### Columns of the organizer tables

The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
The table can be exported.

#### Creating and editing in the table

Create and edit dialogs require a name.
For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.

#### The edit dialog lists the organizer's recipes

Below the fields, the recipes using the organizer are listed alphabetically, 10 to a page, each linking to the recipe, with Previous and Next when there are more.
The dialog opens without waiting for them, and shows no list when there are none.

#### A failed recipe page can be retried

If a page of recipes cannot be loaded, the dialog keeps the page shown, says the recipes failed to load and offers Retry.
If recipes were unlinked meanwhile and the page no longer exists, the last existing one is loaded.

#### Combining two organizers

Combine asks for a source and a target and, once two different ones are chosen, states which is merged into which.
Confirming with a missing or identical choice does nothing.

#### Delete Unused shows what it will delete

Delete Unused lists the organizers on no recipe: the count, the first 10 names and how many more there are, with a warning that it cannot be undone.
With none it only says that there are no unused ones.
