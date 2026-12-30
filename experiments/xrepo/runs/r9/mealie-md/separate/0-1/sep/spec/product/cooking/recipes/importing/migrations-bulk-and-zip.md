# Migrations and bulk imports

## Rules

### A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

### Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

#### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
A recipe that fails gets a failure entry and the others are imported.
An archive that cannot be used ends in a report saying why.

#### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

### A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

### A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

### Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

#### A report with no entries is a failure

A bulk import or migration that ends without a single entry, for example an empty list or an archive with no recipes, gets the status failure.

#### Three addresses are read at a time

A bulk import reads at most three addresses at once and saves the recipes only after all have been read, in the order of the list.

#### A bulk import takes tools but not the page's tags

Unlike a single import, a bulk import has no switch for the page's tags and categories: a recipe gets those given with its address.
The page's tools are taken over.

#### The bulk report names each address or recipe

The report is called 'Bulk Import'.
A success entry names the recipe; a failure entry names the address and keeps the error text, whether reading or saving failed.

#### A bulk import announces itself once, at the start

One recipe-created event carrying the report id is published when the bulk import is accepted, before any recipe exists.

### Importing Mealie's own recipes

A recipe exported from Mealie, as a zip or as pasted JSON, is recreated in the importer's group.

#### Mealie imports match units and foods exactly

For a zip or pasted export, a unit or food is matched to the group's by id, name, plural, abbreviation or alias without approximate matching, and is otherwise created in the group.

#### A recipe zip needs a JSON file

The recipe is taken from a .json file in the zip and its picture from a .webp file; other files, such as assets, are not imported.
A zip without a JSON file creates nothing and the request fails.

#### Sub-recipe links survive only inside the group

A reference to another recipe is kept when that recipe exists in the importer's group and is removed otherwise.
Tags, categories and tools that cannot be resolved are left out.

#### A free recipe id is kept

An exported recipe keeps its id when no recipe on the installation uses it, in any group; otherwise it gets a new one, so an export can be imported back where it came from.

#### An imported rating becomes the importer's

A rating that comes with an imported recipe is recorded as the importer's own rating, not as a favourite.

### Migration behaviour per app

How an export of another app is read, what each source maps to and how failures show.

#### Archive paths cannot reach outside the archive

A picture path named inside an export is followed only when it points to a file inside the unpacked archive; other paths are ignored.

#### A limit on one file does not apply to nested zips

A zip inside a migration archive may be over the 100 MiB single-file limit; its contents are charged against the same 5 GiB and file count as the outer archive.

Why: Nested archives are only unpacked through the shared budget, so a zip of zips cannot multiply the limits and nothing large is read whole into memory.

#### A migration runs inside the request

POST /api/groups/migrations answers only when the import has finished, with the report summary.
With add_migration_tag, off by default, every recipe gets a tag named after the source, and no recipe-created events are published.

#### An unexpected error leaves the report in progress

Only a too large archive is turned into a failure entry for the archive as a whole.
Another error that stops the run, such as a corrupt zip file, fails the request and the report stays in progress.

#### Plan to Eat and MyRecipeBox pictures are downloaded

These exports give picture addresses, which are downloaded one by one after the recipes are saved, under the same address safety rules as other fetches.

#### Plan to Eat accepts a zip or a bare CSV

A ZIP, CSV or TXT file is accepted; a file that is neither a zip nor UTF-8 text gets a failure entry.
Course and cuisine become categories, the main ingredient becomes a tag, and rows without a title are skipped.

#### Nextcloud recipes with the same name collapse

Within one Nextcloud archive, recipes whose names give the same slug are imported only once, without a report entry for the others.

#### Copy Me That's made-this mark sets last made

A recipe marked as made in the export gets the time of the import as the household's last made date.

#### Tandoor ingredients arrive as text

Each Tandoor ingredient is stored as one note line made of amount, unit and food, not as linked units and foods; a step's name becomes the heading of its first ingredient.
Working time is the cook time, and working plus waiting the total.

#### Cook'n also brings units and foods

Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'.
A recipe without its own picture takes the chapter's or else the cookbook's.

### Bulk import, migrations and reports in the app

The pages that start imports of many recipes and show what happened to each.

#### Bulk import takes one address per row

The page starts with one empty row; rows can be added and removed.
A checkbox shows category and tag selectors for every row.

#### A pasted list replaces the rows

Bulk add takes one address per line, ignores blank lines and replaces the existing rows.
It offers helpers that trim lines, remove each line's first character and split numbered lists.

#### A started bulk import locks the button

Once the server accepts the list, a message says the import has started, and Create stays disabled until Clear empties the rows; a refused list shows a failure message.
Create is also disabled with no rows, but empty rows are not filtered out.

#### Past imports are listed as a table

The bulk page lists bulk import reports and the migrations page migration reports, with category, name, time and status, 50 per page.
The list is loaded when the page opens and after starting an import, not refreshed while an import runs.

#### A report opens once its import has ended

Clicking a report row opens its entries; a row still in progress does not react.

#### A report shows success per entry

Each entry has a success or failure icon, a message and a time; an entry with error details can be expanded to read them.
The column titles are in English in every language.

#### The migrations page is for advanced users

A user without advanced features who opens the migrations page is sent to the home page.

#### Choosing a source explains its archive

The migrations page starts on older Mealie.
Each source shows a description, for most also an example of the archive's folder layout, and limits the file chooser to its file type: .csv for MyRecipeBox, .zip, .csv or .txt for Plan to Eat, .zip for the others.

#### Starting a migration

Submit is disabled until a file is chosen, and the card shows a loading bar while the request runs; the new report then appears at the top of the list.

#### Tagging migrated recipes is off by default

A checkbox, unticked and not remembered, tags all recipes of the migration; its label names the source by its internal name, such as mealie_alpha.
