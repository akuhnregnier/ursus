# Importing web pages

## Rules

### Only members of the group get the creation pages

The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.

### Web addresses and pasted pages

Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.

#### A recipe is created from a web address

When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
The page's tools are taken over; its tags and categories only when asked for.
The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).

#### Pages are read by the best method that works

A page is read from its structured recipe data first.
Failing that, a video address is transcribed when the group has an audio provider.
Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.

#### A recipe is created from pasted HTML or JSON

When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
Input without recipe data answers 400.

#### Many addresses are imported in the background with a report

When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
An address that fails gets a failure entry and does not stop the others.
Tags and categories given with an address replace the recipe's own.

#### A group can have AI refine recipes that were scraped without it

When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none.
A failure keeps the recipe as scraped.

### Fetching pages and images

Imports that start from an address download the page and its picture over the network, with bot-protection workarounds, time budgets and operator settings for a proxy and a headless browser.

#### A missing picture never fails an import

When a recipe's picture cannot be downloaded, is refused or is not served as an image type, the recipe is still saved, without a picture.

#### Certificates of fetched sites are not verified

Pages and images are downloaded even when the site's TLS certificate is invalid or missing.

Why: Downloaded content is treated as untrusted anyway, and some recipe sites have no valid certificate.

#### A blocked request is retried as another browser

A page or image request imitates Chrome, Firefox, Safari or Edge in random order.
A bot challenge (a 4xx other than 404 and 410, a 503, a challenge header or challenge markers at the start of the page) moves on to the next browser; any other error status, such as 404 or 500, ends the fetch at once.

#### Fetching has time budgets

Each attempt has a 15 second timeout, and new browser attempts stop once 45 seconds have passed.
On 429 or 503 Mealie waits about 1 second, or as long as Retry-After asks up to 5 seconds, before the next attempt.

#### A scraper proxy is used always or only as a fallback

When the operator sets a scraper proxy, by default every fetch goes through it.
In fallback mode a direct fetch is tried first and the proxy only when every browser was blocked.

#### A headless browser is the last resort for blocked pages

When every attempt at a page was blocked and FlareSolverr is configured, the page is fetched through it, with 60 seconds by default to solve it.
Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.

#### A refused page address gives a general error

An address import whose page address is internal, denied or cannot be resolved answers 400 with a general unknown-error message, not BAD_RECIPE_DATA.
A page that simply cannot be fetched, such as a 404, answers BAD_RECIPE_DATA.

#### Imported pictures are stored as WebP in three sizes

A picture that is stored for a recipe is converted to WebP, turned according to its camera orientation, and kept as an original and two smaller versions.

### Turning a page into a recipe

What is found on a web page or in pasted input is normalised into recipe fields before it is saved.

#### Imported text is stripped of markup

Scraped and migrated text has HTML entities decoded and tags removed; paragraph ends and line breaks become new lines, and repeated spaces are collapsed.

#### A time is a duration only when it is unambiguous

An ISO 8601 duration or a bare number, read as minutes, is stored as seconds.
Other wording, and durations with years or months, stay as the source's text.

#### Tags and categories from a source are found by slug or created

A tag or category that a source names and an import takes over is linked to the group's one with the same slug, and is otherwise created in the group.

#### New imports start with the household's recipe settings

A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
A Mealie zip or pasted export keeps its exported settings, apart from being public.

#### The address may sit inside other text

The first thing in the submitted text that starts with http://, https:// or www. and runs to the next space is used as the address.
Text without one is refused with 400 BAD_RECIPE_DATA without any fetch.

#### A failing reading method is skipped

When one method of reading a page fails, for example because the AI provider is rate limited or a video cannot be downloaded, the next method is tried.
An address import can therefore succeed with only the bare Open Graph recipe.

#### The bare fallback recipe has English placeholders

A recipe made from Open Graph data alone has the ingredient 'Could not detect ingredients' and the step 'Could not detect instructions', in English whatever the user's language.

#### Servings and yield are told apart

A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.

#### Nutrition values are reduced to numbers

Of a scraped or migrated nutrition value only the first number is kept, with a decimal comma read as a point.
Sodium and cholesterol written in grams are converted to milligrams.

#### Page keywords become title-cased tags

Keywords and categories found on a page are split at commas when given as one text, trimmed and title-cased, and duplicates are merged.

#### Distorting image resizes are removed

When an image address carries a Cloudinary transformation with both width and height and no crop mode, the height is dropped so that the picture is not stretched.

#### Step headings and line breaks are recovered from structured data

The page's structured instructions replace the flattened step text when they only add line breaks, or when they add headings and still contain every step of the flat text.

#### Pasted JSON must start with a brace

Pasted input that begins with '{' is read as schema.org structured data.
Anything else, including a JSON list or JSON with leading blanks, is read as an HTML page.

#### AI suggestions can create organizers on address imports

On an address import with tags or categories asked for, names that AI proposes and the group does not have are created.
The AI import creates them only when the user asks for that.

#### A single import announces the new recipe

An import from an address, pasted input, AI or a zip publishes a recipe-created event for the importer's household once the recipe is saved.

#### A scrape can be tried without saving

Any signed-in user can send an address to POST /api/recipes/test-scrape-url and gets the raw structured data found, or with useOpenAI the AI's recipe, or a sentence saying nothing was found.
A page that takes too long to read answers 408, and nothing is stored.

### The recipe creation page

The group's creation page offers, from one drop-down, import from an address, bulk address import, HTML or JSON, AI, creating by name, a Mealie zip and the scraper debugger.
Opening the page without a method lands on import from an address.

#### The sidebar's Create menu

The Create button in the sidebar offers Import (from an address), Import with AI when AI is enabled, and Create for typing a recipe by hand.

#### Creating by name opens the editor

The page for a hand-written recipe asks only for a name, says it must be unique, and keeps the button disabled while the name is blank.
The new recipe opens in edit mode.

#### The zip import page

The page accepts one .zip file, says it must have been exported from Mealie and enables the button once a file is chosen.
On success it opens the recipe; it offers none of the other import options.

#### A failed zip import says only that something went wrong

Any failed zip upload, a too large archive included, shows the same general error message.
The button shows no loading state while uploading.

#### The scraper debugger shows what would be read

The debugger takes an address and shows the scraped recipe as read-only JSON, as text or as a tree; it saves no recipe.
With AI enabled a checkbox, off each time, makes it use AI.

### Import pages for addresses and pasted data

The pages for importing one address or pasted HTML or JSON, with their options, progress and errors.

#### A shared link opens the import page

The address /r/create/url forwards a signed-in user to their group's import page with its parameters; anyone else goes to sign-in and comes back afterwards.

#### The address is taken from shared data

The address field is filled from the shared address parameter, or else from the first http or https address in the shared text.
The user still has to press the button; nothing is submitted automatically.

#### Old bookmarklet parameters set the options

With a pre-filled address, use_keywords=1 or 0 and edit=1 or 0 in the address bar set the keyword and edit-mode checkboxes, and so change the remembered choices.

#### The address page points to the other ways in

The page links to the bulk importer and the HTML or JSON page, and to AI import when enabled.
With an audio provider it also says that videos can be transcribed.

#### A failed address import shows fixed advice

The error box says the site may block scraping, links to pasting the HTML (and to AI import when enabled) and to recipe markup references and the issue tracker.
It does not show the server's message, and stays visible while the next try runs.

#### Pasted data can be edited as JSON

A switch turns the text box into a JSON editor.
Text that is not JSON is wrapped as the value of a data field, and switching back turns the object into text; the switch is not remembered.

#### A failed paste shows the server's message when it says more

The error box shows the server's message, except for bare error codes and connection fallbacks, where it shows general advice about the input.
