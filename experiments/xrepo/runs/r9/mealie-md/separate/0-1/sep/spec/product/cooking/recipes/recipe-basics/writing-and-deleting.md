# Writing and deleting recipes

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A recipe-created entry appears on its timeline and a notification event is sent.
A name from which no slug can be made is refused with 400.

#### The slug follows the name and is numbered when taken

The slug is made from the name, at most 250 characters.
A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.

#### Creating a recipe from a web page or pasted HTML or JSON

A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
When nothing can be read the request fails with 400.
Tags and categories of the source are taken only when asked for.

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
A zip brings the image; pasted JSON brings no image, assets or comments.
A zip over 100 MiB unpacked or over 100 files is refused with 413.

#### Saving changes to a recipe

An update, of one recipe or of a list of them, stores the new content and answers with it.
On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.

#### Tags, categories and tools come from the recipe's group

A tag, category or tool sent with a recipe change is taken by its id if that belongs to the group, else matched by name or slug within the group, else created there.
One of another group is never linked.

#### A recipe as an ingredient of another

An ingredient may refer to another recipe of the group.
A change that would make a recipe contain itself, directly or through others, is refused with 400.
On PUT, a reference by id or slug that finds no recipe in the group answers 404.

#### Handing a recipe to another owner

The owner or an admin may give a recipe to another user or household of the group.
Unless a household is named, the recipe moves to the new owner's household.
Others get 403, and a user of another group is not accepted.

#### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given.
The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets.
Settings are copied from the original; comments are not.

#### Deleting recipes

Deleting a recipe, or several at once, removes it with its image and assets.
A bulk delete that includes a recipe the requester may not delete deletes none.

#### Tagging, categorizing and settings in bulk

Several recipes of the requester's household are tagged, categorized or given the same settings at once.
Tags and categories are added to those present; new settings replace the old ones except for the lock, which each recipe keeps.
If one recipe may not be changed (403) or is not found among the household's recipes (404), none is changed.

### What a new recipe body may hold

How the calls that make a recipe (POST /api/recipes and its create and import routes) read what they are given and what they answer at the edges.

#### The server sets who owns a new recipe

A recipe made by name, by import or by duplication belongs to the requester, their household and their group, whatever owner, household or group the input names.

Why: A recipe saved from input built elsewhere could keep another owner.

#### Recipe bodies are read leniently

In a recipe body, null lists count as empty, null servings and yield quantity as 0, and numbers given for yield or time texts become text.
Ingredients may be a list of plain strings, which become note lines, and tags, categories and tools may be lists of names.

Why: The same draft shape is built by scrapers, importers and migrations and sent by clients, so every field is optional.

#### Durations in seconds are bounded

totalTimeSeconds, prepTimeSeconds and performTimeSeconds are whole numbers from 0 to 2147483647; anything outside is refused with 422.

Why: This is the largest integer PostgreSQL holds; SQLite would take more, which would break moving the data to PostgreSQL.

#### Extras are kept as they were written

A recipe's extras are free key-value data of the user.
An import of a Mealie export copies them unchanged, also where they contain keys such as a group or household id.

Why: They are user data; rewriting ids inside them would add keys to what the user stored.

#### cookTime is read as performTime

A body from an older client or export that has cookTime and no perform time, neither as text nor in seconds, has it stored as performTime.

#### Length of a step

A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.

#### Numbering of a taken name

When the name of a new recipe is taken, the appended number starts at 1: the name becomes Soup (1) and the slug soup-1.
A long slug is cut so that it stays within 250 characters including the number.

#### A zip without a recipe

POST /api/recipes/create/zip with an archive that holds no .json file creates nothing and answers with a server error, not a 400.

#### Trying an address without saving

POST /api/recipes/test-scrape-url returns what the scraper, or with useOpenAI the AI, reads from an address and saves nothing.
When nothing is read it answers with a sentence saying so, and a scrape that times out answers 408.

#### Imports match foods and units exactly

An imported recipe reuses a food or unit of the group by its id, or by an exact match of name, plural, alias or abbreviation; otherwise a new one is created.
Similar spellings are not merged.

### What an update stores

#### Notifications go to the recipe's household

The notification about a created, duplicated, updated or deleted recipe is sent for the household the recipe belongs to, also when somebody of another household did it.
A list update sends one per household, naming all its recipes.

#### Organizer names resolve before anything is created

A tag, category or tool sent by name is matched ignoring case and surrounding spaces, then by the slug the name would have, so that Veggie! links the existing Veggie.
A name from which no slug can be made never matches by slug.

Why: Creating a second one with the same slug would fail the request with a misleading "Recipe already exists".

#### What PUT leaves out is emptied

A PUT without ingredients, steps, notes, nutrition, assets, tags, categories or tools stores the recipe without them.
The 422 answer to a PUT without a name advises using PATCH instead.

#### Missing settings fall back to open defaults

A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, comments enabled, unlocked.
The household's recipe preferences are not consulted.

#### Renaming to a taken slug is refused

Unlike a new recipe, a recipe renamed with PUT or PATCH to a name whose slug another recipe of the group has is not numbered: the request answers 400 "Recipe already exists".

#### The old address stops working

After a rename the recipe is found under its new slug and its id; the old slug answers 404.

#### A sent rating is replaced by the average

When an update changes a recipe's rating, the value stored is the average of the ratings above 0 that users gave it, not the number sent.

#### Updating a list is not all or nothing

PUT or PATCH on /api/recipes with a list saves the recipes one after another.
If one fails, those before it stay saved, the rest are not touched and no notification is sent.

#### List updates don't translate refusals

When a recipe in a list update is missing or may not be changed, the answer is a server error instead of the 404 or 403 that the single call gives.

#### The last-made call

PATCH /api/recipes/{slug}/last-made needs a timestamp field, which may be null to clear the date.
It takes slug or id, answers with the recipe, sends a recipe-updated notification and answers 404 for an unknown recipe.

#### Updates delete unlisted asset files

After every PUT or PATCH, files in the recipe's asset folder that the recipe's asset list does not name are deleted.
Removing an asset is done by saving the recipe without it.

### Copies and removals

#### Duplicating under the same name

A duplicate without a new name takes the original's name, which is then numbered as taken.
The call answers 201 with the whole new recipe and accepts the original's slug or id.

#### A duplicate loses its step-ingredient links

The copy's ingredients get new reference ids, but its steps still point at the original ids, so the links from steps to ingredients do not lead anywhere in the copy.

#### Links in steps point at the copy

Where a step's text contains the original recipe's id, as image links to its assets do, the copy's text contains its own id.

#### A duplicate has no creation entry

Unlike a recipe created by name or import, a duplicate gets no recipe-created entry on its timeline.

#### Failed file copy does not fail a duplicate

If the image and assets cannot be copied, the duplicate is still created and the failure is only logged.

#### Deleting one recipe

DELETE /api/recipes/{slug} takes slug or id and answers with the recipe as it was.
An unknown one answers 404.

#### Unknown slugs in a bulk delete

A bulk delete by an admin skips slugs that don't exist and deletes the others.
For anyone else, an unknown or repeated slug makes the whole request answer 403 and nothing is deleted.
