# Getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer. Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

## Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says. The visibility that the source carries is never taken over.

## Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one. The operator can allow hosts or networks, and can deny them; deny wins. A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not. Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

Applies to: Web addresses and pasted pages, Imports with AI providers, Migrations from other apps.

## An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it. A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.

## An imported recipe names its source

Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.

## A failed import entry says which input it was

In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why. People could not tell which of 300 recipes to add by hand.

## What an import leaves out is in its report

When a way of importing added from now on takes a recipe over but leaves out a part of it, such as an image or an attachment, the report has an entry with success true that names the recipe and the part. People found the gaps months later, after they had deleted the old app.

## The same input twice in one call is imported once

A way of importing added from now on that takes a list imports an address or file that is in it twice only once, and reports the repeat as a successful entry saying it was skipped. Pasted lists left people with doubles to clean up.

## An interrupted import does not stay in progress

If the server stops during a background import of a kind added from now on, at its next start it adds a failed entry saying that the import was interrupted and closes the report, before it takes requests. People waited for days on imports that were long dead.

## The parser keeps the line it was given

Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it. A wrong guess could not be checked once the line was gone.

## Of a range of amounts the parser takes the lower one

A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note. Averages and upper ends surprised people who were shopping.

## An import creates no food or unit unasked

A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true. Imports filled the lists with near-duplicates.

Applies to: Foods, units and labels.

## Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook. People found their menu full of cookbooks they never set up.

Applies to: Cookbooks and organizers.

## Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments. Strangers' words appeared under the importer's name.

Applies to: What people add to recipes, and share links.

## Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own. Headings such as For the sauce ended up on shopping lists.

Applies to: Recipes.

## Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives. People started the same job again because nothing showed that it was running.

Applies to: the whole product.

## An uploaded file is judged by its content

Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them. Renamed phone files failed with errors nobody understood.

Applies to: the whole product.

## Error sentences show nothing of the server's insides

In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log. People could not act on them, and they ended up in screenshots.

Applies to: the whole product.

## Temporary files are removed when the work ends

Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start. Failed uploads filled people's disks.

Applies to: Administration and scheduled tasks, Recipes.

## AI entry points are hidden without a default provider

While the group has no AI enabled, the app leaves AI import out of the creation page's drop-down and the sidebar's Create menu, drops the hints that point to it, and leaves the AI parser and the debugger's AI option out.

Applies to: The recipe creation page, Import pages for addresses and pasted data, The ingredient parsing dialog.

## After an import the app opens the new recipe

After a successful import from an address, pasted data or AI, the app opens the new recipe, in edit mode if asked to stay there and with the parsing dialog if parsing was asked for.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## Address fields accept only web addresses

Address fields on the import pages are checked for being an http or https address and otherwise show an invalid-address message. On the pasted-data and AI pages the address may stay empty.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## A running import shows its progress under the button

While an import from an address, pasted data or AI runs, the button shows a loading state and the latest progress message appears below it. If the connection ends without an outcome, the page treats it as a failure.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## New tags show up without a reload

After an import that asked for keywords as tags, or an AI import allowed to create organizers, the app reloads the group's tags.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## Only members of the group get the creation pages

The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.

Applies to: The recipe creation page, Import pages for addresses and pasted data, The Import with AI page, Bulk import, migrations and reports in the app.

## A failed import keeps what was entered

When an import from an address, pasted data or AI fails, the page stays, shows an error box and keeps the input and options for another try.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## Reports and AI providers are deleted without confirmation

The delete buttons on report lists and on AI providers remove the item at once. A failure shows a message on the bulk page and for providers, but not on the migrations page.

Applies to: Bulk import, migrations and reports in the app, AI provider and prompt settings pages.

## A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import. When that import fails, the answer says the export is invalid; it never falls back to the web scraper. All other pasted input is scraped.

Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.

Applies to: A recipe is created from pasted HTML or JSON, A pasted Mealie export keeps the recipe's structure.

## Import options are remembered in the browser

The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them. Only parsing afterwards starts switched on.

Why: A user who imports repeatedly keeps the same choices; they are per browser, not per account.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## Going back does not import again

Before it opens the new recipe, the app replaces the history entry of the import page with a clean one, so going back shows an empty form.

Why: Back navigation must not repeat the import.

Applies to: Import pages for addresses and pasted data, The Import with AI page.

## Import report: what an import did, entry by entry

A bulk address import and a migration leave a report of their group, with one entry per thing that succeeded or failed. Its status is in progress until the end, then success when all entries succeeded, failure when none did, partial otherwise. Every member of the group, of any household, can list, read and delete the group's reports.

## Web addresses and pasted pages

Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.

### A recipe is created from a web address

When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug. The page's tools are taken over; its tags and categories only when asked for. The recipe keeps the address as its origin, and has an image only when one was actually downloaded. When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).

Follows: A group's AI providers and the roles they play.

### Pages are read by the best method that works

A page is read from its structured recipe data first. Failing that, a video address is transcribed when the group has an audio provider. Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it. Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.

Builds on: A recipe is created from a web address.

### A recipe is created from pasted HTML or JSON

When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved. Input without recipe data answers 400.

### Many addresses are imported in the background with a report

When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards. An address that fails gets a failure entry and does not stop the others. Tags and categories given with an address replace the recipe's own.

Follows: Import report: what an import did, entry by entry.

Builds on: A recipe is created from a web address.

### A group can have AI refine recipes that were scraped without it

When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none. A failure keeps the recipe as scraped.

Follows: A group's AI providers and the roles they play.

Builds on: A recipe is created from a web address.

## Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own. Only compiling and building may fail the import; the later steps are skipped when they fail. The workflow never saves: its caller does. Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable, and a failed refinement is worth less than the recipe that would be lost with it.

Applies to: Imports with AI providers, Pages are read by the best method that works, A group can have AI refine recipes that were scraped without it.

### A group's AI providers and the roles they play

A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio. AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider. Deleting a provider clears the roles it had. A new group has none.

### A recipe is created with AI from any mix of sources

A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree. The first image becomes the cover. The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider. The older image import answers the same way.

Follows: A group's AI providers and the roles they play.

### Uploaded documents are read as sources

PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources. A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF. A document that cannot be read answers 400 with a message naming the file.

Builds on: A recipe is created with AI from any mix of sources.

### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated. Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.

Builds on: A recipe is created with AI from any mix of sources.

### A video address is read from its subtitles or audio

With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription. Without an audio provider the address is read as a web page.

Follows: A group's AI providers and the roles they play.

Builds on: A recipe is created with AI from any mix of sources.

### Provider keys, headers and parameters are write-only

No response ever holds a provider's API key, and header and parameter values come back redacted. An edit that leaves them out or redacted keeps the stored ones only while the base address is unchanged; a changed address needs new values, so that a secret never goes to another host.

Follows: A group's AI providers and the roles they play.

### Group managers set up providers and test them

Only users who may manage the group can read or change providers, roles and prompts. A provider can be tested before or after saving by a real request, which also says whether it can read images; an audio-only provider is tested by transcription. A failed test names the kind of error and status, never the provider's response body.

Follows: A group's AI providers and the roles they play.

### A group can add to or replace the AI prompts

A group can append to a built-in prompt or replace it, give instructions for all prompts (append only), and reset to the default. Those group-wide instructions are not added to system prompts, which transcribe sources faithfully. A replaced prompt is marked when the built-in one has changed since. Customizations apply to that group only.

Builds on: AI recipes are built by one step-wise workflow that only drafts.

## Migrations from other apps

Importing an export archive of another recipe app, and the reports that say what happened.

### An archive of another app is imported and answered with its report

A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n. The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source. A recipe that fails gets a failure entry and the others are imported. An archive that cannot be used ends in a report saying why.

Follows: Import report: what an import did, entry by entry.

### Importing again makes renamed copies with their own files

When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.

Builds on: An archive of another app is imported and answered with its report.

## Single imports can report their progress as they run

The imports from an address, from pasted input and with AI also exist as streams (the same address ending in /stream). They send progress events and end with exactly one outcome: done with the new slug, or an error with a message. An AI failure is shown as a translated message without the provider's or a library's text.

Builds on: A recipe is created from a web address, A recipe is created from pasted HTML or JSON, A recipe is created with AI from any mix of sources.

## A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group. It is not a generic zip import. An archive that is too large answers 413.

## A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for. Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

Builds on: A recipe is created from pasted HTML or JSON.

## Ingredient lines are parsed into quantity, unit, food and note

A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI. Each result keeps the input and says how confident the parser is. Alternatives such as 'stock or broth' become substitutions or stay as text. Parsing saves nothing.

- An AI answer with another number of ingredients than was sent is refused.

## Parsed units and foods are matched to the group's own

A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name. A unit and food that together name a known food are read as that food.

Builds on: Ingredient lines are parsed into quantity, unit, food and note.

## Fetching pages and images

Imports that start from an address download the page and its picture over the network, with bot-protection workarounds, time budgets and operator settings for a proxy and a headless browser.

### A missing picture never fails an import

When a recipe's picture cannot be downloaded, is refused or is not served as an image type, the recipe is still saved, without a picture.

Applies to: Turning a page into a recipe, Bulk address import, AI import processing, Migration behaviour per app.

### Certificates of fetched sites are not verified

Pages and images are downloaded even when the site's TLS certificate is invalid or missing.

Why: Downloaded content is treated as untrusted anyway, and some recipe sites have no valid certificate.

Applies to: Fetching pages and images, Turning a page into a recipe.

### A blocked request is retried as another browser

A page or image request imitates Chrome, Firefox, Safari or Edge in random order. A bot challenge (a 4xx other than 404 and 410, a 503, a challenge header or challenge markers at the start of the page) moves on to the next browser; any other error status, such as 404 or 500, ends the fetch at once.

### Fetching has time budgets

Each attempt has a 15 second timeout, and new browser attempts stop once 45 seconds have passed. On 429 or 503 Mealie waits about 1 second, or as long as Retry-After asks up to 5 seconds, before the next attempt.

### A scraper proxy is used always or only as a fallback

When the operator sets a scraper proxy, by default every fetch goes through it. In fallback mode a direct fetch is tried first and the proxy only when every browser was blocked.

### A headless browser is the last resort for blocked pages

When every attempt at a page was blocked and FlareSolverr is configured, the page is fetched through it, with 60 seconds by default to solve it. Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.

### A refused page address gives a general error

An address import whose page address is internal, denied or cannot be resolved answers 400 with a general unknown-error message, not BAD_RECIPE_DATA. A page that simply cannot be fetched, such as a 404, answers BAD_RECIPE_DATA.

### Imported pictures are stored as WebP in three sizes

A picture that is stored for a recipe is converted to WebP, turned according to its camera orientation, and kept as an original and two smaller versions.

## Turning a page into a recipe

What is found on a web page or in pasted input is normalised into recipe fields before it is saved.

### Imported text is stripped of markup

Scraped and migrated text has HTML entities decoded and tags removed; paragraph ends and line breaks become new lines, and repeated spaces are collapsed.

Applies to: Turning a page into a recipe, Migration behaviour per app, AI import processing.

### A time is a duration only when it is unambiguous

An ISO 8601 duration or a bare number, read as minutes, is stored as seconds. Other wording, and durations with years or months, stay as the source's text.

Applies to: Turning a page into a recipe, Migration behaviour per app, AI import processing.

### Tags and categories from a source are found by slug or created

A tag or category that a source names and an import takes over is linked to the group's one with the same slug, and is otherwise created in the group.

Applies to: Turning a page into a recipe, Bulk address import, Importing Mealie's own recipes, Migration behaviour per app.

### New imports start with the household's recipe settings

A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments. A Mealie zip or pasted export keeps its exported settings, apart from being public.

Applies to: Turning a page into a recipe, Bulk address import, AI import processing, Migration behaviour per app, Importing Mealie's own recipes.

### The address may sit inside other text

The first thing in the submitted text that starts with http://, https:// or www. and runs to the next space is used as the address. Text without one is refused with 400 BAD_RECIPE_DATA without any fetch.

### A failing reading method is skipped

When one method of reading a page fails, for example because the AI provider is rate limited or a video cannot be downloaded, the next method is tried. An address import can therefore succeed with only the bare Open Graph recipe.

### The bare fallback recipe has English placeholders

A recipe made from Open Graph data alone has the ingredient 'Could not detect ingredients' and the step 'Could not detect instructions', in English whatever the user's language.

### Servings and yield are told apart

A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.

### Nutrition values are reduced to numbers

Of a scraped or migrated nutrition value only the first number is kept, with a decimal comma read as a point. Sodium and cholesterol written in grams are converted to milligrams.

### Page keywords become title-cased tags

Keywords and categories found on a page are split at commas when given as one text, trimmed and title-cased, and duplicates are merged.

### Distorting image resizes are removed

When an image address carries a Cloudinary transformation with both width and height and no crop mode, the height is dropped so that the picture is not stretched.

### Step headings and line breaks are recovered from structured data

The page's structured instructions replace the flattened step text when they only add line breaks, or when they add headings and still contain every step of the flat text.

### Pasted JSON must start with a brace

Pasted input that begins with '{' is read as schema.org structured data. Anything else, including a JSON list or JSON with leading blanks, is read as an HTML page.

### AI suggestions can create organizers on address imports

On an address import with tags or categories asked for, names that AI proposes and the group does not have are created. The AI import creates them only when the user asks for that.

Builds on: Page keywords become title-cased tags.

### A single import announces the new recipe

An import from an address, pasted input, AI or a zip publishes a recipe-created event for the importer's household once the recipe is saved.

### A scrape can be tried without saving

Any signed-in user can send an address to POST /api/recipes/test-scrape-url and gets the raw structured data found, or with useOpenAI the AI's recipe, or a sentence saying nothing was found. A page that takes too long to read answers 408, and nothing is stored.

## Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

### A report with no entries is a failure

A bulk import or migration that ends without a single entry, for example an empty list or an archive with no recipes, gets the status failure.

Applies to: Bulk address import, Migration behaviour per app.

### Three addresses are read at a time

A bulk import reads at most three addresses at once and saves the recipes only after all have been read, in the order of the list.

### A bulk import takes tools but not the page's tags

Unlike a single import, a bulk import has no switch for the page's tags and categories: a recipe gets those given with its address. The page's tools are taken over.

### The bulk report names each address or recipe

The report is called 'Bulk Import'. A success entry names the recipe; a failure entry names the address and keeps the error text, whether reading or saving failed.

### A bulk import announces itself once, at the start

One recipe-created event carrying the report id is published when the bulk import is accepted, before any recipe exists.

## Importing Mealie's own recipes

A recipe exported from Mealie, as a zip or as pasted JSON, is recreated in the importer's group.

### Mealie imports match units and foods exactly

For a zip or pasted export, a unit or food is matched to the group's by id, name, plural, abbreviation or alias without approximate matching, and is otherwise created in the group.

Applies to: Importing Mealie's own recipes.

### A recipe zip needs a JSON file

The recipe is taken from a .json file in the zip and its picture from a .webp file; other files, such as assets, are not imported. A zip without a JSON file creates nothing and the request fails.

### Sub-recipe links survive only inside the group

A reference to another recipe is kept when that recipe exists in the importer's group and is removed otherwise. Tags, categories and tools that cannot be resolved are left out.

### A free recipe id is kept

An exported recipe keeps its id when no recipe on the installation uses it, in any group; otherwise it gets a new one, so an export can be imported back where it came from.

### An imported rating becomes the importer's

A rating that comes with an imported recipe is recorded as the importer's own rating, not as a favourite.

## AI import processing

Text, images, documents and videos are prepared, sent to the group's AI providers and turned into a drafted recipe.

### Source text for AI is capped at 100,000 characters

Longer source text is cut and marked as truncated. Several sources share the limit fairly, so a long web page cannot push out a short note pasted with it.

Applies to: AI import processing.

### A cut-off or filtered AI answer counts as a failure

An answer that the provider stopped for length or content filtering is not used. Each request waits as long as the provider's own timeout setting.

Applies to: AI import processing, Ingredient parsing.

### Several sources are labelled and combined

With more than one usable source, they are given to the recipe builder as labelled sections in the order images, web page, document, pasted content, with the pasted content preferred on disagreement. A source without a recipe in it is left out.

### Readable text skips the reading request

Plain text, schema.org JSON and HTML with embedded structured data are used directly; only images and pages without structured data are first transcribed by AI.

### A video that cannot be read falls back to the page

In an AI import, when an address looks like a video but downloading or transcribing it fails, the address is read as a web page instead.

### Subtitles are preferred in five languages

A video's subtitles, uploaded or automatic, are used in the order English, French, Spanish, German, Italian; without any, the audio is transcribed. The operator can give a cookie file for video downloads.

### A document is recognised by its file name

The file extension decides how a document is read, text and Markdown files must be UTF-8, and a document with fewer than 20 characters of text is unreadable. Several documents are joined, each under its file name.

### Images with the same file name overwrite each other

Uploaded images are stored by file name for the import, so of several with the same name only the last one's picture is read.

### Images are shrunk before they go to the provider

An image sent to AI is re-encoded as JPEG at quality 80 with neither side over 2048 pixels.

### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built. A translation that comes back without ingredients and steps is discarded.

### Steps are linked to ingredients and notes

The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one. It splits off a heading only for a step that has none.

### Only 200 existing tags are shown to AI

The organizer request lists all the group's categories and tools but at most 200 tags; suggestions are still matched against all tags. When the group has none and none may be created, the AI import makes no organizer request.

## Ingredient parsing

Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.

### An alternative ingredient never creates a food

No parser makes up a new food for a substitute: an alternative that matches none of the group's foods is kept as text.

Why: A substitution can only refer to a food that exists; a reference to any other would be dropped on saving and the alternative lost.

Applies to: Ingredient parsing.

### The default parser knows the group's units

The default parser is given the group's unit names and abbreviations, and matches a parsed food to the group's from a similarity of 85 and a unit from 70 out of 100.

### A second measurement goes into the note

With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.

### Only a bare known food becomes a substitution reference

With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a food of the group; otherwise it is kept as substitution text.

### The brute force parser assumes one and scores matches

A single word is read as a food with quantity 1. Confidence is the average of four parts, where quantity and note always count as sure and a unit or food counts as unsure when it matches none of the group's.

### The AI parser sends all lines at once and scores itself

All lines go to the group's default provider in one request, together with the group's units. Quantity is sure only when it agrees with a simple reading of the line, and the note by the share of its words found in the line.

## Migration behaviour per app

How an export of another app is read, what each source maps to and how failures show.

### Archive paths cannot reach outside the archive

A picture path named inside an export is followed only when it points to a file inside the unpacked archive; other paths are ignored.

Applies to: Migration behaviour per app.

### A limit on one file does not apply to nested zips

A zip inside a migration archive may be over the 100 MiB single-file limit; its contents are charged against the same 5 GiB and file count as the outer archive.

Why: Nested archives are only unpacked through the shared budget, so a zip of zips cannot multiply the limits and nothing large is read whole into memory.

Applies to: Migration behaviour per app.

### A migration runs inside the request

POST /api/groups/migrations answers only when the import has finished, with the report summary. With add_migration_tag, off by default, every recipe gets a tag named after the source, and no recipe-created events are published.

### An unexpected error leaves the report in progress

Only a too large archive is turned into a failure entry for the archive as a whole. Another error that stops the run, such as a corrupt zip file, fails the request and the report stays in progress.

### Plan to Eat and MyRecipeBox pictures are downloaded

These exports give picture addresses, which are downloaded one by one after the recipes are saved, under the same address safety rules as other fetches.

### Plan to Eat accepts a zip or a bare CSV

A ZIP, CSV or TXT file is accepted; a file that is neither a zip nor UTF-8 text gets a failure entry. Course and cuisine become categories, the main ingredient becomes a tag, and rows without a title are skipped.

### Nextcloud recipes with the same name collapse

Within one Nextcloud archive, recipes whose names give the same slug are imported only once, without a report entry for the others.

### Copy Me That's made-this mark sets last made

A recipe marked as made in the export gets the time of the import as the household's last made date.

### Tandoor ingredients arrive as text

Each Tandoor ingredient is stored as one note line made of amount, unit and food, not as linked units and foods; a step's name becomes the heading of its first ingredient. Working time is the cook time, and working plus waiting the total.

### Cook'n also brings units and foods

Cook'n units and foods that the group lacks are created, ingredients are linked to them, and each recipe's category is 'cookbook - chapter'. A recipe without its own picture takes the chapter's or else the cookbook's.

## The recipe creation page

The group's creation page offers, from one drop-down, import from an address, bulk address import, HTML or JSON, AI, creating by name, a Mealie zip and the scraper debugger. Opening the page without a method lands on import from an address.

### The sidebar's Create menu

The Create button in the sidebar offers Import (from an address), Import with AI when AI is enabled, and Create for typing a recipe by hand.

### Creating by name opens the editor

The page for a hand-written recipe asks only for a name, says it must be unique, and keeps the button disabled while the name is blank. The new recipe opens in edit mode.

### The zip import page

The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen. On success it opens the recipe; it offers none of the other import options.

### A failed zip import says only that something went wrong

Any failed zip upload, a too large archive included, shows the same general error message. The button shows no loading state while uploading.

### The scraper debugger shows what would be read

The debugger takes an address and shows the scraped recipe as read-only JSON, as text or as a tree; it saves no recipe. With AI enabled a checkbox, off each time, makes it use AI.

## Import pages for addresses and pasted data

The pages for importing one address or pasted HTML or JSON, with their options, progress and errors.

### A shared link opens the import page

The address /r/create/url forwards a signed-in user to their group's import page with its parameters; anyone else goes to sign-in and comes back afterwards.

### The address is taken from shared data

The address field is filled from the shared address parameter, or else from the first http or https address in the shared text. The user still has to press the button; nothing is submitted automatically.

Builds on: A shared link opens the import page.

### Old bookmarklet parameters set the options

With a pre-filled address, use_keywords=1 or 0 and edit=1 or 0 in the address bar set the keyword and edit-mode checkboxes, and so change the remembered choices.

Builds on: Import options are remembered in the browser.

### The address page points to the other ways in

The page links to the bulk importer and the HTML or JSON page, and to AI import when enabled. With an audio provider it also says that videos can be transcribed.

### A failed address import shows fixed advice

The error box says the site may block scraping, links to pasting the HTML (and to AI import when enabled) and to recipe markup references and the issue tracker. It does not show the server's message, and stays visible while the next try runs.

### Pasted data can be edited as JSON

A switch turns the text box into a JSON editor. Text that is not JSON is wrapped as the value of a data field, and switching back turns the object into text; the switch is not remembered.

### A failed paste shows the server's message when it says more

The error box shows the server's message, except for bare error codes and connection fallbacks, where it shows general advice about the input.

## The Import with AI page

One form that takes an address, text or JSON, images and documents and makes one recipe of them.

### The AI page says when AI is not set up

Opened without AI enabled, the page shows only a notice that a default provider must be configured in the group's AI settings; there is no form.

### AI import needs at least one source

The button stays disabled until there is an address, text, an image or a document. While the import runs, the inputs and options are disabled.

### Images are left out without an image provider

Without an image provider the page says one is needed, offers no paste button and accepts only documents; image files that get chosen anyway are dropped without a message.

### Unsupported files are refused when chosen

A file that is neither a supported document nor an image raises a message naming it; for a .doc file the message suggests converting it to .docx. Other chosen files are still added.

### Images can be pasted from the clipboard

With an image provider, an image can be added by a Paste button or by pasting on the page, and several pastes add up.

### Images can be cropped and rotated before sending

Each image gets a preview in which it can be cropped, rotated or removed.

### The user picks the cover image

With more than one image, each but the first has a button to set it as cover, which swaps it with the first; the first is marked as the cover.

Builds on: Images can be cropped and rotated before sending.

### What creating organizers means is told in a tooltip

The explanation that found tags, categories and tools are always matched, and that the option also creates missing ones, is shown only as a tooltip on a help icon.

### A failed AI import keeps the form

The AI page shows the server's error message, or general advice about the sources if there is none.

## Bulk import, migrations and reports in the app

The pages that start imports of many recipes and show what happened to each.

### Bulk import takes one address per row

The page starts with one empty row; rows can be added and removed. A checkbox shows category and tag selectors for every row.

### A pasted list replaces the rows

Bulk add takes one address per line, ignores blank lines and replaces the existing rows. It offers helpers that trim lines, remove each line's first character and split numbered lists.

Builds on: Bulk import takes one address per row.

### A started bulk import locks the button

Once the server accepts the list, a message says the import has started, and Create stays disabled until Clear empties the rows; a refused list shows a failure message. Create is also disabled with no rows, but empty rows are not filtered out.

Builds on: Bulk import takes one address per row.

### Past imports are listed as a table

The bulk page lists bulk import reports and the migrations page migration reports, with category, name, time and status, 50 per page. The list is loaded when the page opens and after starting an import, not refreshed while an import runs.

### A report opens once its import has ended

Clicking a report row opens its entries; a row still in progress does not react.

Builds on: Past imports are listed as a table.

### A report shows success per entry

Each entry has a success or failure icon, a message and a time; an entry with error details can be expanded to read them. The column titles are in English in every language.

Builds on: A report opens once its import has ended.

### The migrations page is for advanced users

A user without advanced features who opens the migrations page is sent to the home page.

### Choosing a source explains its archive

The migrations page starts on older Mealie. Each source shows a description, for most also an example of the archive's folder layout, and limits the file chooser to its file type: .csv for MyRecipeBox, .zip, .csv or .txt for Plan to Eat, .zip for the others.

### Starting a migration

Submit is disabled until a file is chosen, and the card shows a loading bar while the request runs; the new report then appears at the top of the list.

Builds on: Choosing a source explains its archive.

### Tagging migrated recipes is off by default

A checkbox, unticked and not remembered, tags all recipes of the migration; its label names the source by its internal name, such as mealie_alpha.

Builds on: Choosing a source explains its archive.

## The ingredient parsing dialog

A dialog on the recipe page that parses the recipe's ingredient lines, lets the user settle doubtful ones and saves the result.

### The default parser depends on the language

With nothing stored, English users start on the language model parser and others on the brute force parser. The chosen parser is remembered in the browser and never overridden.

Why: The language model parser is trained on English recipes; in other languages it finds the amount but usually not the unit.

Applies to: The ingredient parsing dialog.

### Only doubtful lines are stepped through

A line is shown for review when its confidence is below 85 percent or its food or unit does not exist in the group yet; sub-recipe lines never are. With none, the dialog goes straight to the final review.

Why: The user should spend time only on lines the parser is unsure about or that would add new data.

Applies to: The ingredient parsing dialog.

### Unparsed ingredients prompt a parse

In the recipe editor, when no ingredient has a food or a unit, a notice explains this and offers a Parse button.

### A hint warns that the language model parser is for English

When it is selected in a non-English language, the dialog says it usually misses units there and suggests another parser.

Builds on: The default parser depends on the language.

### Changing the parser parses again

From the dialog the user can retry or choose another parser; the lines are parsed afresh and edits made in the dialog are discarded.

### An introduction counts what needs review

After parsing, a first screen says how many lines were parsed automatically and how many need review. Ticking don't show again skips it from then on in this browser.

### A missing food or unit can be created in place

A line with an unknown food or unit has a button to create it, and the new one is reused on later lines with the same name. Without permission the dialog says it cannot create it.

Builds on: Only doubtful lines are stepped through.

### An unknown name can become an alias

If the user picks an existing food or unit for an unknown name, a button adds that name as its alias, and later lines with the same name use it.

Builds on: Only doubtful lines are stepped through.

### A line can be deleted during review

Ticking delete turns the Next button into a delete button for that line.

Builds on: Only doubtful lines are stepped through.

### A final review lists every ingredient

All lines can be edited, dragged into another order, deleted (not the last one) and have lines inserted above or below; each parsed line shows its original text. An empty list starts with one blank line.

### Saving the dialog saves the recipe

Save replaces the recipe's ingredients and saves the recipe at once, then closes the dialog. Section titles and the links from steps to ingredients are kept, and the editor stays in edit mode if it was open.

## AI provider and prompt settings pages

Where a group's providers, their roles and prompts are set up in the app.

### Group AI settings need the manage permission

The group settings page, which holds providers and prompts, sends users without that permission home. Administrators can edit the same for any group on its admin page.

### Roles are saved with Update, providers at once

Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.

### Enrichment needs a default provider

The checkbox for enriching non-AI imports is disabled while no default provider is chosen. With providers but no default, a warning icon with a tooltip says so.

### What the provider form requires

Name, model and, for a new provider, API key are required before it can be saved or tested; the timeout starts at 300 seconds. Headers and parameters sit in a folded advanced section.

### A changed base address asks for the secrets again

When an edited provider's base address changes, the form requires a new API key and, if hidden header or parameter values exist, opens the advanced section, warns, and blocks saving and testing until they are retyped.

Builds on: What the provider form requires.

### The test result says whether images work

Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or the provider is text-only, when that was checked.

Builds on: What the provider form requires.

### Editing a prompt

Each prompt can be left as default, appended to or replaced; replacing starts from the built-in text, which can also be viewed read-only. Changed prompts are labelled, and one whose built-in text has changed gets a warning.

### Prompts are saved one at a time

A prompt's Save is enabled only when it differs from what is stored and has text, or goes back to default. Saving keeps unsaved edits in other prompts; saving empty global instructions removes them.

Builds on: Editing a prompt.
