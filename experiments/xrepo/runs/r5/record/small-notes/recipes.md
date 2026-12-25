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

## Last made is kept per household, not on the recipe

When a recipe was last made is recorded for each household separately. Recording, moving back or clearing it affects the household of the requester only. Sorting and filtering a list by last made uses the requester's household.

## Recipe: owned by a user and household, shared with the group

A recipe belongs to a group, to one household of it and to one user, its owner. Its slug is its address and is unique within the group; another group may use the same slug. Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.

## Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body. Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group. PUT keeps the image when the body does not mention it.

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
