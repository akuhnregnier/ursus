# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Who may change a recipe

A recipe may be changed by its owner and by an admin. Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households. This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written. Only the owner locks or unlocks a recipe, not even an admin. The exception is when the recipe was last made, which any user of the group records for their own household.

## Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits. Anyone else gets 403.

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403. What stands there already stays readable. The older call for a new comment doesn't check that yet.

Applies to: What people add to recipes, and share links.

## Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5. Servings of 0 mean that nobody stated them, and stay 0. The yield is not rounded this way.

## Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others. People complained about the same three dishes.

## An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists. People's bookmarks and links in family chats went dead after a typo was fixed.

## A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate. A new variant otherwise looked as if the family had already cooked it.

## Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves. People changed recipes that they had not seen on their screen.

## At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed. Larger calls ran into timeouts and left people unsure what had happened.

## An export says what it left out

A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name. People deleted originals trusting an export that was silently incomplete.

## Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing. A mistyped year kept a dish at the top of the last-made order for months.

## An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf. Families collected the same dish several times without noticing.

Applies to: Getting recipes in.

## Headings are not things to buy

Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line. People found "For the sauce" on their list in the shop.

Applies to: Shopping lists.

## A new recipe setting changes no existing recipe

A recipe setting added from now on has a household preference as its default for new recipes, and existing recipes behave as they did before. People disliked going through hundreds of recipes after an update.

Applies to: Households.

## What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter. People found a useful selection and then could not keep it as a cookbook.

Applies to: Cookbooks and organizers.

## Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for. Entries with equal names or dates showed up twice while others never appeared.

Applies to: the whole product.

## Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data. Phone pictures lay sideways and could reveal where a family lives.

Applies to: the whole product.

## A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404. Files stayed reachable without sign-in after people thought they had taken them away.

Applies to: the whole product.

## Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate. On the recipe page their menu offers only printing and print preferences.

Applies to: The recipe page, Recipe actions menu, Browsing and searching recipes, Rating and recording cooking.

## Viewing choices are remembered in the browser

Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account. They do not follow the user to another device.

Applies to: Browsing and searching recipes, Reading along while cooking.

## Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown. Nothing of it is saved to the recipe.

Applies to: Reading along while cooking.

## The newest search or sort wins

In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.

Applies to: Browsing and searching recipes.

## Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved. While the editor is open, the browser also warns before reloading or closing the tab.

Applies to: Editing a recipe on its page.

## Pictures and new files are stored at once, the rest on Save

Uploading, fetching, pasting or deleting the picture and adding a file take effect immediately, also if the edit is then discarded. Removing a file from the list, like all text and settings changes, counts only after Save.

Applies to: Editing a recipe on its page.

## Deleting a recipe, a picture or exports asks first

Deleting a recipe from its page, menu or in bulk, deleting its picture and purging exports each open a confirmation dialog.

Applies to: Editing a recipe on its page, Recipe actions menu, Recipe data page.

## Last made is kept per household, not on the recipe

When a recipe was last made is recorded for each household separately. Recording, moving back or clearing it affects the household of the requester only. Sorting and filtering a list by last made uses the requester's household.

Why: A recipe is shared by the households of a group, and each cooks it on its own days; for the same reason a locked recipe does not refuse it.

## Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

Applies to: Reading along while cooking.

## Recipe: owned by a user and household, shared with the group

A recipe belongs to a group, to one household of it and to one user, its owner. Its slug is its address and is unique within the group; another group may use the same slug. Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.

## Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body. Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group. PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings. The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

Applies to: Writing recipes.

### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug. It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences. A recipe-created entry appears on its timeline and a notification event is sent. A name from which no slug can be made is refused with 400.

Follows: Recipe: owned by a user and household, shared with the group.

### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters. A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug. Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

Follows: Recipe: owned by a user and household, shared with the group.

### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error. When nothing can be read the request fails with 400. Tags and categories of the source are taken only when asked for.

Follows: Recipe: owned by a user and household, shared with the group.

### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept. Whether it is public follows the importing household. Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced. A zip brings the image; pasted JSON brings no image, assets or comments. A zip over 100 MiB unpacked or over 100 files is refused with 413.

Follows: Recipe: owned by a user and household, shared with the group.

### Saving changes to a recipe

An update, of one recipe or of a list of them, stores the new content and answers with it. On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.

Follows: Recipe: owned by a user and household, shared with the group.

Builds on: Creating a recipe by name.

### Tags, categories and tools come from the recipe's group

A tag, category or tool sent with a recipe change is taken by its id if that belongs to the group, else matched by name or slug within the group, else created there. One of another group is never linked.

Follows: Recipe: owned by a user and household, shared with the group.

### A recipe as an ingredient of another

An ingredient may refer to another recipe of the group. A change that would make a recipe contain itself, directly or through others, is refused with 400. On PUT, a reference by id or slug that finds no recipe in the group answers 404.

Follows: Recipe: owned by a user and household, shared with the group.

### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group. Unless a household is named, the recipe moves to the new owner's household. Others get 403, and a user of another group is not accepted.

Follows: Recipe: owned by a user and household, shared with the group.

### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given. The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets. Settings are copied from the original; comments are not.

Follows: Recipe: owned by a user and household, shared with the group.

### Deleting recipes

Deleting a recipe, or several at once, removes it with its image and assets. A bulk delete that includes a recipe the requester may not delete deletes none.

Follows: Recipe: owned by a user and household, shared with the group.

### Tagging, categorizing and settings in bulk

Several recipes of the requester's household are tagged, categorized or given the same settings at once. Tags and categories are added to those present; new settings replace the old ones except for the lock, which each recipe keeps. If one recipe may not be changed (403) or is not found among the household's recipes (404), none is changed.

Follows: Recipe: owned by a user and household, shared with the group.

## Reading and finding

Reading one recipe, and listing, filtering and searching the recipes of the group.

### Reading one recipe

A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private. To other groups it answers 404.

Follows: Recipe: owned by a user and household, shared with the group.

### Listing recipes in pages and orders

The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all. Without a search it is ordered by creation, newest first, unless another order is asked for. A random order needs a seed and is the same for the same seed. Ordering by rating uses the requester's own rating, else the recipe's.

Follows: Recipe: owned by a user and household, shared with the group.

### Searching recipes

A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first. On PostgreSQL it also finds near spellings.

Follows: Recipe: owned by a user and household, shared with the group.

Builds on: Listing recipes in pages and orders.

### Narrowing the list by organizers, foods, households or cookbook

The list is narrowed by categories, tags, tools, foods and households. For each of the first four, one match is enough unless all are required. A food also matches where it is only a substitute. Asking for a cookbook applies the cookbook's filter instead of these.

Follows: Recipe: owned by a user and household, shared with the group.

Builds on: Listing recipes in pages and orders.

## Images, assets and exports

The picture and attached files of a recipe, and ways to take recipes out of Mealie.

### Setting and removing the picture

A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed. Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404. An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.

Follows: Recipe: owned by a user and household, shared with the group.

### Attaching files to a recipe

A file is attached to a recipe by upload, or an image of at most 5 MiB by URL. Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG. A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.

Follows: Recipe: owned by a user and household, shared with the group.

### Exporting one recipe

A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read. Another group's recipe answers 404 too. A share link gives it as a zip holding its JSON and original image.

Follows: Recipe: owned by a user and household, shared with the group.

### Exporting several recipes

Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token. Exports expire after a day and can all be purged.

Follows: Recipe: owned by a user and household, shared with the group.

## What a new recipe body may hold

How the calls that make a recipe (POST /api/recipes and its create and import routes) read what they are given and what they answer at the edges.

### The server sets who owns a new recipe

A recipe made by name, by import or by duplication belongs to the requester, their household and their group, whatever owner, household or group the input names.

Why: A recipe saved from input built elsewhere could keep another owner.

Applies to: What a new recipe body may hold, Copies and removals.

### Recipe bodies are read leniently

In a recipe body, null lists count as empty, null servings and yield quantity as 0, and numbers given for yield or time texts become text. Ingredients may be a list of plain strings, which become note lines, and tags, categories and tools may be lists of names.

Why: The same draft shape is built by scrapers, importers and migrations and sent by clients, so every field is optional.

Applies to: What a new recipe body may hold, What an update stores.

### Durations in seconds are bounded

totalTimeSeconds, prepTimeSeconds and performTimeSeconds are whole numbers from 0 to 2147483647; anything outside is refused with 422.

Why: This is the largest integer PostgreSQL holds; SQLite would take more, which would break moving the data to PostgreSQL.

Applies to: What a new recipe body may hold, What an update stores.

### Extras are kept as they were written

A recipe's extras are free key-value data of the user. An import of a Mealie export copies them unchanged, also where they contain keys such as a group or household id.

Why: They are user data; rewriting ids inside them would add keys to what the user stored.

Applies to: What a new recipe body may hold.

### cookTime is read as performTime

A body from an older client or export that has cookTime and no perform time, neither as text nor in seconds, has it stored as performTime.

### Length of a step

A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.

### Numbering of a taken name

When the name of a new recipe is taken, the appended number starts at 1: the name becomes Soup (1) and the slug soup-1. A long slug is cut so that it stays within 250 characters including the number.

### A zip without a recipe

POST /api/recipes/create/zip with an archive that holds no .json file creates nothing and answers with a server error, not a 400.

### Trying an address without saving

POST /api/recipes/test-scrape-url returns what the scraper, or with useOpenAI the AI, reads from an address and saves nothing. When nothing is read it answers with a sentence saying so, and a scrape that times out answers 408.

### Imports match foods and units exactly

An imported recipe reuses a food or unit of the group by its id, or by an exact match of name, plural, alias or abbreviation; otherwise a new one is created. Similar spellings are not merged.

## What an update stores

The finer behavior of PUT and PATCH on /api/recipes, for one recipe or a list, and of recording when a recipe was last made.

### Notifications go to the recipe's household

The notification about a created, duplicated, updated or deleted recipe is sent for the household the recipe belongs to, also when somebody of another household did it. A list update sends one per household, naming all its recipes.

Applies to: What a new recipe body may hold, What an update stores, Copies and removals.

### Organizer names resolve before anything is created

A tag, category or tool sent by name is matched ignoring case and surrounding spaces, then by the slug the name would have, so that Veggie! links the existing Veggie. A name from which no slug can be made never matches by slug.

Why: Creating a second one with the same slug would fail the request with a misleading "Recipe already exists".

Applies to: What an update stores, Export and bulk action calls.

### What PUT leaves out is emptied

A PUT without ingredients, steps, notes, nutrition, assets, tags, categories or tools stores the recipe without them. The 422 answer to a PUT without a name advises using PATCH instead.

### Missing settings fall back to open defaults

A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, comments enabled, unlocked. The household's recipe preferences are not consulted.

### Renaming to a taken slug is refused

Unlike a new recipe, a recipe renamed with PUT or PATCH to a name whose slug another recipe of the group has is not numbered: the request answers 400 "Recipe already exists".

### The old address stops working

After a rename the recipe is found under its new slug and its id; the old slug answers 404.

### A sent rating is replaced by the average

When an update changes a recipe's rating, the value stored is the average of the ratings above 0 that users gave it, not the number sent.

### Updating a list is not all or nothing

PUT or PATCH on /api/recipes with a list saves the recipes one after another. If one fails, those before it stay saved, the rest are not touched and no notification is sent.

### List updates don't translate refusals

When a recipe in a list update is missing or may not be changed, the answer is a server error instead of the 404 or 403 that the single call gives.

Builds on: Updating a list is not all or nothing.

### The last-made call

PATCH /api/recipes/{slug}/last-made needs a timestamp field, which may be null to clear the date. It takes slug or id, answers with the recipe, sends a recipe-updated notification and answers 404 for an unknown recipe.

### Updates delete unlisted asset files

After every PUT or PATCH, files in the recipe's asset folder that the recipe's asset list does not name are deleted. Removing an asset is done by saving the recipe without it.

## Copies and removals

The finer behavior of duplicating and deleting recipes.

### Duplicating under the same name

A duplicate without a new name takes the original's name, which is then numbered as taken. The call answers 201 with the whole new recipe and accepts the original's slug or id.

### A duplicate loses its step-ingredient links

The copy's ingredients get new reference ids, but its steps still point at the original ids, so the links from steps to ingredients do not lead anywhere in the copy.

### Links in steps point at the copy

Where a step's text contains the original recipe's id, as image links to its assets do, the copy's text contains its own id.

### A duplicate has no creation entry

Unlike a recipe created by name or import, a duplicate gets no recipe-created entry on its timeline.

### Failed file copy does not fail a duplicate

If the image and assets cannot be copied, the duplicate is still created and the failure is only logged.

### Deleting one recipe

DELETE /api/recipes/{slug} takes slug or id and answers with the recipe as it was. An unknown one answers 404.

### Unknown slugs in a bulk delete

A bulk delete by an admin skips slugs that don't exist and deletes the others. For anyone else, an unknown or repeated slug makes the whole request answer 403 and nothing is deleted.

## Picture and asset calls

The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.

### Permission is checked before anything is fetched or written

A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.

Why: A download or file write cannot be undone by the later check of the recipe update.

Applies to: Picture and asset calls.

### A bad upload does not destroy the picture

A new picture replaces the old files only after all its sizes could be made from it.

Why: Writing straight to the live files would destroy the existing picture when processing fails.

Applies to: Picture and asset calls.

### A recipe claims a picture only when one was saved

If fetching a picture from an address fails, the answer is 400 and the recipe's image value stays as it was. A successful change gives the recipe a new image value.

Why: Otherwise every display of the recipe would ask for a file that isn't there.

Applies to: Picture and asset calls.

### Fetched assets have their own size limit

An asset taken from an address may be at most 5 MiB; a larger one is refused with 400.

Why: A downloaded asset is stored as it is instead of being re-encoded, so the download needs a ceiling.

Applies to: Picture and asset calls.

### Which pictures can be uploaded

PUT /api/recipes/{slug}/image takes the file and its extension: jpg, jpeg, jpe, jfif, png, webp, heic, avif, gif, bmp, tif or tiff, in any case and with or without a dot. Other extensions and files that are no image answer 400.

### The three picture sizes

A recipe picture is kept at most 2048 pixels wide or high, as a reduced copy of at most 1024, and as a 600 by 600 thumbnail cropped from the centre, all WebP at quality 80. A source with a side under 300 pixels is not cropped or enlarged for the thumbnail.

### Refusals for a picture address

Setting the picture from an address answers 400 saying which failed: it is not an image, its domain is not allowed, or it could not be downloaded.

### Removing the picture

DELETE /api/recipes/{slug}/image deletes all three sizes, empties the recipe's image value and answers with a success message.

### Sending an empty image in an update

A PUT or PATCH with image set to null removes the recipe's picture mark but leaves the files on disk.

### The accepted asset types

An asset's extension must be one of avif, bmp, gif, heic, heif, jpg, jpeg, png, webp, m4v, mov, mp4, webm, m4a, mp3, docx, md, odt, pdf, rtf, txt, csv or json, in any case; otherwise 400. The upload needs name, icon, extension and file, and has no size limit of its own.

### How an asset file is named

The file name is the slug of the asset's name plus the extension; a name that yields no slug is refused with 400. If the file exists already, eight random characters are added.

### Name of an asset from an address

POST /api/recipes/{slug}/assets/url names the asset after the file name in the address, or image when that yields no slug, and gives it the icon mdi-file-image. The extension comes from the answer's content type, not the address.

## Paging, ordering and search parameters

The parameters of GET /api/recipes for pages, order, filters and search.

### Ties are broken so pages don't overlap

Recipes that are equal in the requested order are further ordered by id when the list is paged.

Why: Databases may return tied rows in a different order for each page.

Applies to: Paging, ordering and search parameters.

### Page numbers and sizes

Pages hold 50 recipes unless perPage says otherwise. page -1 is the last page, any other page below 1 is the first, and a page past the end is empty.

### Ordering by several fields

orderBy takes a comma-separated list, each field optionally with :asc or :desc; otherwise orderDirection applies, which is desc by default. orderByNullPosition puts empty values first or last. An unknown field or direction answers 400.

### Unknown organizer slugs are ignored

A category, tag, tool or household slug that matches nothing is dropped from the filter. If none of the named slugs of one kind exists, the list is not narrowed by that kind at all.

### The cookbook parameter

cookbook takes a cookbook's id or slug within the group, and an unknown one answers 404. Its filter applies together with a queryFilter of the request.

### One word of a search is enough

Without fuzzy matching, a recipe matches when any word of the search occurs in it. A part in quotes is kept together, and a quoted search on PostgreSQL is not fuzzy.

### Only the start of long texts is searched

Search looks at the first 255 characters of a recipe's name and of its description.

### A requested order comes after relevance

With a search, orderBy only orders recipes that relevance leaves tied: whether the whole search occurs in the name, or on fuzzy search how close the name is.

## Recipe suggestions from foods and tools

GET /api/recipes/suggestions returns recipes of all households of the group that can be cooked with given foods and tools, each with its missing foods, substituted foods and missing tools.

### Suggestion limits and defaults

At most limit recipes are returned, 10 by default. Recipes missing more than maxMissingFoods or maxMissingTools, both 5 by default, are left out. Ingredients without a linked food don't count.

### Without foods or tools, what is on hand is used

When a request names neither foods nor tools, the household's foods on hand are the chosen foods, and a household with none gets an empty list. With includeFoodsOnHand false nothing is matched and recipes are listed in the requested order.

### Order of suggestions

Suggestions come with fewest missing tools first, then fewest missing foods, then most chosen foods used, then most covered by a substitute, and last by orderBy, newest first by default. A recipe must use at least one chosen food, as written or through a substitute.

### Substitutes cover missing foods

Unless includeSubstitutions is false, a food counts as present when a substitute named on the ingredient or on the food is chosen or on hand. The answer names the substitute, preferring the ingredient's own.

## Export and bulk action calls

The finer behavior of the export routes and of the bulk actions under /api/recipes/bulk-actions.

### Some changes notify nobody

Setting or removing a picture, adding an asset, and bulk tagging, categorizing, settings and deleting send no recipe notification.

Applies to: Picture and asset calls, Export and bulk action calls.

### Export templates

GET /api/recipes/exports lists two templates: raw, the recipe as a JSON file, and zip, the JSON with the original image. An unknown template_name answers with a server error.

### An unknown slug fails a bulk export

If one chosen slug is not a recipe of the requester's household, the bulk export answers with a server error and no export is listed.

### Purging exports

DELETE /api/recipes/bulk-actions/export/purge removes the group's export entries and files, including archive files without an entry, and answers how many were deleted. Asking to download an unknown export answers 404.

### A failed save is skipped silently

If saving one recipe fails during bulk tagging, categorizing or settings, it is logged, the others are still changed and the request succeeds.

## The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits. While that household's preferences are not loaded, other households' members see no button.

### The address can open a mode or a scale

Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale. Leaving the mode removes its parameter.

### A recipe a visitor cannot load leads to the group page

When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some. Nutrition and files appear only if the recipe's settings show them.

### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them. A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds only blanks. A Delete button appears on a comment for its author and for admins and deletes without asking. Comments are not shown in cook mode or in the editor.

## Editing a recipe on its page

The recipe page switches into an editor for the recipe's content, settings, picture and files.

### Saving from the editor

Save refuses a form that does not validate, such as an empty name. After success the page returns to reading, and if the name change gave a new slug, the address changes to it.

### Changing the owner in the editor

The owner field lists users with their household's name. It is enabled only for the current owner and admins.

### Only the owner can switch the lock

In the recipe settings the Locked switch is disabled for everyone but the owner. The public switch notes that group and household privacy also decide whether the recipe is visible.

### Pasting an image asks before using it

While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation. Further pastes are ignored while that upload runs.

Builds on: Pictures and new files are stored at once, the rest on Save.

### Adding ingredients

A member adds an empty row, a row that refers to another recipe (with quantity 1), or many at once. Rows can be dragged into a new order or have one inserted above or below, and a newly added row takes the focus.

### Bulk add takes one ingredient per line

Blank lines are dropped. Helpers trim whitespace, cut the first character of each line, or split a paragraph at numbers such as 1) or 1.

### Unparsed ingredients prompt parsing

When a recipe has ingredients but none has a food or unit, the editor shows a notice with a Parse button. Saving the parser's result saves the whole recipe at once and returns to the editor if it was open.

### Linking ingredients and notes to a step

A dialog lists ingredients not yet linked apart from those linked to other steps, grouped by ingredient section, plus the notes. Auto ticks ingredients recognised in the step's text, and Next step saves and moves on.

### Images dropped into a step

An image file, or an image address dragged from another page, is attached to the recipe as a file and embedded at the end of the step. A failed address shows 'Failed to attach image', and a blob address is rejected with advice to save the image first.

### Adding a file

The dialog takes a name, an icon and a file. Without a name the file name minus its extension is used, and without a file an error is shown.

### Opening, downloading and embedding files

Image files open in the viewer and other files in a new tab, and each can be downloaded. In the editor, Copy puts an image tag for the file on the clipboard.

## Reading along while cooking

Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.

### Cook mode

Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens. If any step has linked ingredients, it shows one column of steps with their ingredients, followed by the ingredients linked to no step.

### Keeping the screen awake

Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open. It is on by default.

### Ticked ingredients last for the browser session

Ingredients ticked on a recipe stay ticked across reloads in the same tab session, kept per recipe. They can also be copied as text, with section titles in brackets.

### Steps can be marked off

Clicking a step while reading marks it off, and clicking a section title does so for all steps of the section or takes it back. This is forgotten when the page is left.

### Scaling by servings

The reader enters a number of servings or steps it up and down, and can reset to the original. The base is the servings, else the yield, else 1. Editing is offered only if some ingredient has a food or unit, and stepping down stops at 1.

### Choosing a unit system

The reader picks As written, Metric or Imperial (US) units for ingredients. The control is disabled when no ingredient of the recipe can be converted, and the editor always shows the stored values.

Builds on: Quantities stay as written until the reader opts in.

### Print preferences

The reader chooses the picture's place (left, right, hidden) and whether to print description, notes, nutrition, substitutions, ingredients under each step and ingredients of linked recipes, with a preview. By default the picture is left and description, notes and substitutions are on, the others off.

## Recipe actions menu

The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating, planning, shopping and deleting.

### Share gives a plain link for public recipes

If the recipe, its household and its group are all public, Share opens the device's share sheet with the recipe's address, or copies it and says so. Otherwise it opens the dialog for share links.

### Download creates a share link

Download makes a new share link for the recipe and fetches its zip through it. PDF download shows 'Preparing PDF...' until the file has arrived.

### Duplicating from the menu

A dialog proposes the current name for the copy, and the app then opens the copy.

### Delete in the menu is for owner and admin

The menu lists Delete only for the owner or an admin, and warns an admin who is not the owner that the recipe isn't theirs. The editor's Delete button is shown to everyone who can edit. After deleting, the app goes to the recipe list.

Builds on: Deleting a recipe, a picture or exports asks first.

### Cards offer a shorter menu

A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.

### The group's recipe actions

The recipe page's menu lists the group's custom actions, applied with the current scale. A post action reports that the message was sent or that something went wrong.

## Browsing and searching recipes

The group's recipe list with search, filters and sorting, and the quick search in the header.

### Old filter links keep working

Addresses with the older tags, categories, tools, foods or households parameters are converted into the current filter.

Why: So that old links and saved searches keep working.

Applies to: Browsing and searching recipes.

### The list follows search and filters

The list updates half a second after the search text, filters or order change. Search text and filter are put into the address, so it can be shared; the order is not.

### The last search comes back

Opening the recipe list without parameters restores the last search and filter. Reset clears them and returns to newest first.

Builds on: Viewing choices are remembered in the browser.

### Sort choices

The list sorts by name, created (default, newest first), last made, rating, total time, updated or random, with a switch between ascending and descending. Visitors are not offered last made, and a remembered last made order falls back to created for them.

### Recipes without a total time go last

Sorting by total time puts recipes without one at the end in both directions. Other orders put empty values first when ascending and last when descending.

### More recipes load while scrolling

The list first loads 64 recipes and then 32 at a time. Returning to the list reloads the pages seen and restores the scroll position.

### Random opens one recipe

The Random button opens a random recipe among those matching the current search and filter. It is disabled when the list is empty.

### Quick search from the header

Pressing / outside a text field, or using the header search, opens a dialog with up to 20 matches ordered by name. Arrow keys select, Enter opens the selected or first match, and closing clears the search.

## Rating and recording cooking

The stars, the Last Made button and the I Made This dialog.

### The average is shown only to those who cannot rate

Where a user can rate, the stars show their own rating and never the group's average.

Why: The average is only a fallback for when the reader cannot be offered a rating of their own.

Applies to: Rating and recording cooking.

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

Applies to: Rating and recording cooking.

### Rating with stars

Members rate in whole stars, and clicking the current rating again removes it. They see their own rating, empty if they have none; visitors see the average, with halves.

### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry. Last made moves only if the date is later. The result is reported, including when only the image failed.

### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked. Each ticked one gets its own timeline entry and, if later, the same last made date.

Builds on: I Made This.

### Correcting the last made date

In the editor the same button opens a date picker where the date can be set, also to an earlier one, or cleared. The week starts on the household's first day.

## Recipe data page

A table of the household's recipes for bulk actions and exports.

### The table holds the household's recipes

The page lists only the requester's household's recipes, newest added first, with a search field. Tags, tools and categories are shown as columns by default; others can be switched on.

### Actions on selected recipes

Export, tag, categorize, change settings, change owner and delete are disabled until a recipe is selected. Export and delete list the chosen names, and Export All selects everything.

### Bulk settings start switched off

The bulk settings dialog does not show the recipes' current settings: all switches start off and apply to every selected recipe, except the lock.
