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

## A pasted Mealie export is imported as it is, not scraped

Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import. When that import fails, the answer says the export is invalid; it never falls back to the web scraper. All other pasted input is scraped.

Applies to: A recipe is created from pasted HTML or JSON, A pasted Mealie export keeps the recipe's structure.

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
