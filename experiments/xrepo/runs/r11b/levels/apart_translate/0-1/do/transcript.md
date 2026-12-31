# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
8a882c5 Start
README.md
product
stories
technical
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `stories/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, o
... [4730 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && find docs/spec -type f -name '*.md' | sort | while read f; do echo "=== $f"; grep -nE '^#{1,3} ' "$f"; done
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (36.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/f464578c-d40c-4204-a94c-b1ba05080271/tool-results/b0o0p65r2.txt

Preview (start and end):
 12457 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 34.8KB omitted …]
10:### The permission of every route is listed in one test
=== docs/spec/technical/database.md
1:# Database
3:## Constraints
5:### Database changes come with migrations for both databases
=== docs/spec/technical/outgoing-requests.md
1:# Requests and messages sent out
3:## Decisions
5:### A message is never sent with an empty body
11:### A blocked action target is reported before the answer
17:### The checked address is the one connected to
=== docs/spec/technical/queries.md
1:# Looking up and listing
3:## Decisions
5:### Additions are looked up across households
11:### Public visibility is a condition apart from the visitor's query
=== docs/spec/technical/sign-in.md
1:# Sign-in and sessions
3:## Decisions
5:### The password is changed before everything else
11:### The server sets the session cookie
17:### Sessions from before a password change are refused by their issue time
=== docs/spec/technical/stored-data.md
1:# Stored data
3:## Decisions
5:### A day of cooking counts as its end
11:### The household of an entry is not stored on it
17:### Generated subjects are stored as text keys
=== docs/spec/technical/translations.md
1:# Translations
3:## Constraints
5:### Only the en-US texts are edited by hand
=== docs/spec/technical/web-app.md
1:# Web app
3:## Decisions
5:### Household preferences are fetched again on entry
11:### The tab opens before share links are made
17:### Randomize adds the new meal before it removes the old one
21:### Recipe filtering has one list of fields
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | sort; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 3888 chars</summary>

````
Exit code 1
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
./product/accounts/users/passwords-and-api-tokens.md
./product/accounts/users/registration.md
./product/accounts/users/sign-in-and-sessions.md
./product/cooking/foods-units-labels/data-pages-and-pickers.md
./product/cooking/foods-units-labels/general.md
./product/cooking/foods-units-labels/matching-and-measures.md
./product/cooking/foods-units-labels/merging-and-seeding.md
./product/cooking/foods-units-labels/stored-data-and-api.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/public-access/exploring-public-groups.md
./product/cooking/public-access/general.md
./product/cooking/public-access/group-settings.md
./product/cooking/public-access/shared-recipes-and-media.md
./product/cooking/public-access/visitors-in-the-web-app.md
./product/cooking/recipes/comments-ratings-sharing/comments.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
./product/cooking/recipes/comments-ratings-sharing/share-links.md
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
./product/cooking/recipes/cookbooks-organizers/cookbooks.md
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/cookbooks-organizers/query-filters.md
./product/cooking/recipes/general.md
./product/cooking/recipes/importing/ai-imports-and-providers.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/importing/ingredient-parsing.md
./product/cooking/recipes/impor
... [1388 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'translat|language|locale|import' --include=*.md . 
````
<details><summary>result, 2114 chars</summary>

````
<persisted-output>
Output too large (42.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/f464578c-d40c-4204-a94c-b1ba05080271/tool-results/bwddsychd.txt

Preview (start and end):
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:59:#### Import matches organizer names closely before creating them
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:61:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian is not a match.
[… 40.5KB omitted …]
./stories/cooking/recipes/importing.md:1:# Stories: importing
./stories/cooking/recipes/importing.md:17:As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.
./stories/cooking/recipes/importing.md:19:### AI imports
./stories/cooking/recipes/importing.md:25:As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.
./stories/cooking/recipes/importing.md:39:As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.
./stories/cooking/recipes/importing.md:47:### Migrations and bulk imports
./stories/cooking/recipes/importing.md:59:As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.
./stories/cooking/recipes/importing.md:63:### Importing web pages
./stories/cooking/foods-units-labels.md:11:As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.
./stories/cooking/foods-units-labels.md:45:As a family that writes in its own language I want the ready-made words in that language, so that nobody has to rename them one by one.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/general.md"
}
````
<details><summary>result, 6626 chars</summary>

````
1	# Rules for every way of getting recipes in
2	
3	Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
4	
5	## Rules
6	
7	### An imported recipe belongs to the importer, whatever the source says
8	
9	Whatever brings recipes in creates them in the importer's own group, owned by the importer.
10	Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
11	
12	### Whether an imported recipe is public follows the importing household
13	
14	A recipe brought in from outside is public only as the importing household's preference for new recipes says.
15	The visibility that the source carries is never taken over.
16	
17	### Pages and images are fetched only from addresses that are safe to reach
18	
19	Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
20	The operator can allow hosts or networks, and can deny them; deny wins.
21	A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
22	Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.
23	
24	### An uploaded archive is bounded before it is unpacked
25	
26	Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
27	A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.
28	
29	### An imported recipe names its source
30	
31	Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.
32	
33	### A failed import entry says which input it was
34	
35	In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
36	People could not tell which of 300 recipes to add by hand.
37	
38	### What an import leaves out is in its
... [4126 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md"
}
````
<details><summary>result, 10531 chars</summary>

````
1	# AI imports
2	
3	## Rules
4	
5	### Imports with AI providers
6	
7	A group connects its own AI providers; they read images, documents, videos and pages into recipes.
8	
9	#### A failed refinement does not fail an AI import
10	
11	Only compiling and building may fail the import; the later steps are skipped when they fail.
12	Why: A failed refinement is worth less than the recipe that would be lost with it.
13	
14	#### A group's AI providers and the roles they play
15	
16	A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
17	AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
18	Deleting a provider clears the roles it had.
19	A new group has none.
20	
21	#### A recipe is created with AI from any mix of sources
22	
23	A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
24	The first image becomes the cover.
25	The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
26	The older image import answers the same way.
27	
28	#### Uploaded documents are read as sources
29	
30	PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
31	A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
32	A document that cannot be read answers 400 with a message naming the file.
33	
34	#### An AI import can translate and assigns organizers
35	
36	When a language is asked for and the source is not already in it, the recipe is translated.
37	Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
38	
39	#### A video address is read from its subtitles or audio
40	
41	With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
42	Without an audio provider the address is read as a web page.
43	
44	#### Provider keys, headers and parameters are write-only
45	
46	No response ever holds a provider's API key, and header and parameter values come back redacted.
47	An edit that leaves them out or redacted keeps the stored ones only while the base address is unchanged; a changed address needs new values,
... [8031 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md"
}
````
<details><summary>result, 12294 chars</summary>

````
1	# Importing web pages
2	
3	## Rules
4	
5	### Only members of the group get the creation pages
6	
7	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
8	
9	### Web addresses and pasted pages
10	
11	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
12	
13	#### A recipe is created from a web address
14	
15	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
16	The page's tools are taken over; its tags and categories only when asked for.
17	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
18	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
19	
20	#### Pages are read by the best method that works
21	
22	A page is read from its structured recipe data first.
23	Failing that, a video address is transcribed when the group has an audio provider.
24	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
25	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
26	
27	#### A recipe is created from pasted HTML or JSON
28	
29	When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
30	Input without recipe data answers 400.
31	
32	#### Many addresses are imported in the background with a report
33	
34	When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
35	An address that fails gets a failure entry and does not stop the others.
36	Tags and categories given with an address replace the recipe's own.
37	
38	#### A group can have AI refine recipes that were scraped without it
39	
40	When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none.
41	A failure keeps the recipe as scraped.
42	
43	### Fetching pages and images
44	
45	Imports that start from an address download the page a
... [9794 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md"
}
````
<details><summary>result, 9946 chars</summary>

````
1	# Migrations and bulk imports
2	
3	## Rules
4	
5	### A pasted Mealie export is imported as it is, not scraped
6	
7	Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
8	When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
9	All other pasted input is scraped.
10	
11	Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.
12	
13	### Migrations from other apps
14	
15	Importing an export archive of another recipe app, and the reports that say what happened.
16	
17	#### An archive of another app is imported and answered with its report
18	
19	A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
20	The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
21	A recipe that fails gets a failure entry and the others are imported.
22	An archive that cannot be used ends in a report saying why.
23	
24	#### Importing again makes renamed copies with their own files
25	
26	When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.
27	
28	### A recipe is created from a Mealie export zip
29	
30	When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
31	It is not a generic zip import.
32	An archive that is too large answers 413.
33	
34	### A pasted Mealie export keeps the recipe's structure
35	
36	A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
37	Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.
38	
39	### Bulk address import
40	
41	A list of addresses is imported after the call has returned, with a report of the outcome.
42	
43	#### A report with no entries is a failure
44	
45	A bulk import or migration
... [7446 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ingredient-parsing.md"
}
````
<details><summary>result, 5984 chars</summary>

````
1	# Reading ingredient lines
2	
3	## Rules
4	
5	### The parser keeps the line it was given
6	
7	Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
8	A wrong guess could not be checked once the line was gone.
9	
10	### Of a range of amounts the parser takes the lower one
11	
12	A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
13	Averages and upper ends surprised people who were shopping.
14	
15	### Ingredient lines are parsed into quantity, unit, food and note
16	
17	A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
18	Each result keeps the input and says how confident the parser is.
19	Alternatives such as 'stock or broth' become substitutions or stay as text.
20	Parsing saves nothing.
21	
22	- An AI answer with another number of ingredients than was sent is refused.
23	
24	### Parsed units and foods are matched to the group's own
25	
26	A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
27	A unit and food that together name a known food are read as that food.
28	
29	### Ingredient parsing
30	
31	Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.
32	
33	#### An alternative ingredient never creates a food
34	
35	No parser makes up a new food for a substitute: an alternative that matches none of the group's foods is kept as text.
36	
37	Why: A substitution can only refer to a food that exists; a reference to any other would be dropped on saving and the alternative lost.
38	
39	#### The default parser knows the group's units
40	
41	The default parser is given the group's unit names and abbreviations, and matches a parsed food to the group's from a similarity of 85 and a unit from 70 out of 100.
42	
43	#### A second measurement goes into the note
44	
45	With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.
46	
47	#### Only a bare known food becomes a substitution reference
48	
49	With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a f
... [3484 more characters]
````
</details>

**10. Bash** 
````
cat stories/cooking/recipes/importing.md stories/general.md stories/cooking/general.md technical/ai-imports.md product/general.md product/cooking/general.md product/cooking/recipes/general.md
````
<details><summary>result, 2087 chars</summary>

````
<persisted-output>
Output too large (36.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/f464578c-d40c-4204-a94c-b1ba05080271/tool-results/b9hecan68.txt

Preview (start and end):
# Stories: importing

## Goals

### All of it

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

[… 34.9KB omitted …]
A copy claimed to have been cooked for years.

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace.
People lost years of tagging with one click.

### Imports keep the group's spelling

When a new way of importing matches a category, tag or tool that the group already has, the stored name stays as it is, whatever case the source uses.
An import that turned Dessert into DESSERT had to be cleaned up by hand.
</persisted-output>
````
</details>

**11. Bash** 
````
cat stories/cooking/recipes/importing.md
````
<details><summary>result, 5144 chars</summary>

````
# Stories: importing

## Goals

### All of it

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.

As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.

As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.

### AI imports

As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.

As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.

As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.

As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.

As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.

As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.

### Reading ingredient lines

As a shopper, I want the amounts and foods in a recipe understood as such, so that what I need to buy can be worked out from it.

As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.

As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.

As the one who keeps our kitche
... [2644 more characters]
````
</details>

**12. Bash** 
````
cat technical/ai-imports.md; cat product/general.md
````
<details><summary>result, 16838 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

#### The product runs on SQLite and on PostgreSQL

The product runs on SQLite and on PostgreSQL.

#### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

#### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

#### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

Where the produ
... [14338 more characters]
````
</details>

**13. Bash** 
````
cat product/cooking/general.md product/cooking/recipes/general.md
````
<details><summary>result, 14447 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Rules

### Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

### Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

### A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

### Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

### A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

### Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

### A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

### A planned 
... [11947 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie && grep -rniE 'translat|accept-language|preferred_language|translate_language|translateLanguage' mealie/routes mealie/services mealie/schema mealie/db/models frontend/app/pages frontend/app/composables frontend/app/components/Domain/Recipe 2>/dev/null | grep -vE '\$t\(|i18n\.t\(|translator\.t\(|useI18n|/lang/|local_provider|Translator' | head -60
````
<details><summary>result, 7023 chars</summary>

````
mealie/routes/recipe/_base.py:52:        return RecipeService(self.repos, self.user, self.household, translator=self.translator)
mealie/routes/recipe/timeline_events.py:55:    def _translate_event_subject(self, event: RecipeTimelineEventOut) -> None:
mealie/routes/recipe/timeline_events.py:56:        """Translate auto-generated event subjects into the request's locale.
mealie/routes/recipe/timeline_events.py:61:        Falls back to en-US when the requested locale has not been translated yet.
mealie/routes/recipe/timeline_events.py:69:                translated = self.t(key, name=name)
mealie/routes/recipe/timeline_events.py:70:                if translated == key:
mealie/routes/recipe/timeline_events.py:71:                    translated = get_locale_provider("en-US").t(key, name=name)
mealie/routes/recipe/timeline_events.py:72:                if translated != key:
mealie/routes/recipe/timeline_events.py:73:                    event.subject = translated
mealie/routes/recipe/timeline_events.py:83:            self._translate_event_subject(event)
mealie/routes/recipe/timeline_events.py:118:        self._translate_event_subject(event)
mealie/routes/recipe/recipe_crud_routes.py:193:                scraper = RecipeScraperOpenAI(data.url, self.translator, self.repos)
mealie/routes/recipe/recipe_crud_routes.py:205:            if scraped_data := await RecipeScraperPackage(data.url, self.translator, self.repos).scrape_url():
mealie/routes/recipe/recipe_crud_routes.py:274:        translated string. An exception's own text is not usable here: it carries provider and
mealie/routes/recipe/recipe_crud_routes.py:283:            # these are raised with an already-translated message
mealie/routes/recipe/recipe_crud_routes.py:371:                self.translator,
mealie/routes/recipe/recipe_crud_routes.py:449:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:457:        Optionally specify a language for it to translate the recipe to.
mealie/routes/recipe/recipe_crud_routes.py:463:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:480:        translate_language: Annotated[str | None, Form(alias="translateLanguage")] = None,
mealie/routes/recipe/recipe_crud_routes.py:493:            translate_language=translate_language,
mealie/routes/recipe/recipe_crud_routes.py:507:        ai_service = AIRecipeService(self.repos, self.user, self.household, translator=
... [4523 more characters]
````
</details>

**15. Bash** 
````
grep -niE 'locale|language|lang\b' mealie/db/models/users/users.py mealie/db/models/group/preferences.py mealie/db/models/household/preferences.py mealie/schema/user/user.py; grep -rnE 'translate_language|translateLanguage|translateRecipe|shouldTranslate' mealie/schema mealie/services frontend/app --include=*.py --include=*.ts --include=*.vue | grep -v lib/api/types | head -30; grep -n 'Accept-Language\|accept.language\|accept_language' -ri mealie/routes/_base mealie/lang frontend/app/plugins frontend/app/composables | head
````
<details><summary>result, 2722 chars</summary>

````
mealie/schema/recipe/recipe_scraper.py:46:    translate_language: str | None = None
mealie/schema/recipe/recipe_scraper.py:57:                "translateLanguage": "English",
mealie/services/recipe/ai_recipe_service.py:54:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:79:                translate_language=translate_language,
mealie/services/recipe/ai_recipe_service.py:100:        translate_language: str | None = None,
mealie/services/recipe/ai_recipe_service.py:120:                translate_language=translate_language,
mealie/services/recipe/import_workflow/steps/translate_recipe.py:90:        language = ctx.options.translate_language
mealie/services/recipe/import_workflow/steps/translate_recipe.py:138:                f"Translate the recipe below into {ctx.options.translate_language}.",
mealie/services/recipe/import_workflow/context.py:55:    translate_language: str | None = None
frontend/app/composables/use-new-recipe-options.ts:69:  const translateRecipe = computed({
frontend/app/composables/use-new-recipe-options.ts:72:      return recipeCreatePreferences.value.translateRecipe;
frontend/app/composables/use-new-recipe-options.ts:76:      recipeCreatePreferences.value.translateRecipe = v;
frontend/app/composables/use-new-recipe-options.ts:116:    translateRecipe,
frontend/app/composables/use-users/preferences.ts:81:  translateRecipe: boolean;
frontend/app/composables/use-users/preferences.ts:252:      translateRecipe: false,
frontend/app/lib/api/user/recipes/recipe.ts:247:      translateLanguage?: string | null;
frontend/app/lib/api/user/recipes/recipe.ts:263:    if (payload.translateLanguage) {
frontend/app/lib/api/user/recipes/recipe.ts:264:      formData.append("translateLanguage", payload.translateLanguage);
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:89:          v-model="translateRecipe"
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:215:  translateRecipe,
frontend/app/pages/g/[groupSlug]/r/create/ai.vue:279:      translateLanguage: translateRecipe.value ? i18n.locale.value : null,
mealie/lang/providers.py:43:def get_locale_provider(accept_language: str | None = Header(None)) -> Translator:
mealie/lang/providers.py:45:    accept_language = accept_language or "en-US"
mealie/lang/providers.py:46:    return factory.get(accept_language)
mealie/lang/providers.py:49:def get_locale_config(accept_language: str | None = Header(None)) -> LocaleConfig:
mealie/lang/providers.py:50:    if accept_language and acce
... [222 more characters]
````
</details>

**16. Bash** 
````
grep -rniE '(users?|their|reader|own) (own )?language|chosen language|interface language|locale' docs/spec --include=*.md | cut -c1-260
````
<details><summary>result, 4031 chars</summary>

````
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:119:The Seed button on the foods and units pages asks for a language, preselected to the interface language, and lists the interface languages with how far each is translated.
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:128:The first-time setup offers to use seed data, switched on by default, and then seeds foods and units in the interface language.
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:252:Otherwise the interface language decides: always plural, never, or (the default) plural unless there are both a quantity and a unit.
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:55:Filling a group with ready-made foods, labels and units in a chosen language.
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:70:#### Seeding units adds the common units in a chosen language
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:74:#### Seeding foods adds foods and their labels in a chosen language
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:78:#### The seed language must be a known locale
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:80:A seed request naming something that is not a locale is refused with 422.
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:81:A known locale for which there is no seed list is seeded from the English (en-US) list.
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:128:POST /api/groups/seeders/foods and /units take a locale and do the work within the request, answering 'Seeding Successful'.
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:131:#### The locale must be written exactly
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:133:The seed locale is one of a fixed set of codes such as en-US or de-DE and is case-sensitive: 'EN-us' is refused with 422.
docs/spec/product/cooking/foods-units-labels/general.md:3:The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
docs/spec/product/cooking/general.md:187:Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale.
docs/spec/product/accounts/administration/ai-an
... [1531 more characters]
````
</details>

**17. Bash** 
````
cat > /tmp/spec.py <<'EOF'
from pathlib import Path
base = Path("docs/spec")
imp = base / "product/cooking/recipes/importing"

def sub(path, old, new):
    text = path.read_text()
    assert text.count(old) == 1, (path, old)
    path.write_text(text.replace(old, new))

sub(imp / "general.md", "### Pages and images are fetched only", """### An imported recipe is saved in the importer's language

Every way of importing translates a recipe written in another language into the language of the person importing, and saves the translation in place of the original.
Their language is the one the app is shown in to them; a call to the API that names no language is not translated.
Translating needs AI: where the group has none enabled, or the translation fails, the recipe is saved in the words it came in and the import does not fail for it.

### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as they were.
A translation that comes back without ingredients and steps is discarded.

### Pages and images are fetched only""")
sub(imp / "general.md", "staying in edit mode, parsing afterwards, translating and creating organizers", "staying in edit mode, parsing afterwards and creating organizers")

ai = imp / "ai-imports-and-providers.md"
sub(ai, """#### An AI import can translate and assigns organizers

When a language is asked for and the source is not already in it, the recipe is translated.
""", """#### An AI import assigns organizers

""")
sub(ai, """#### Numbers survive translation

A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
A translation that comes back without ingredients and steps is discarded.

""", "")

sub(imp / "migrations-bulk-and-zip.md", "When that import fails, the answer says", "It is [translated](general.md#an-imported-recipe-is-saved-in-the-importers-language) like any other import.\nWhen that import fails, the answer says")

(base / "open.md").write_text("""# Open questions

## Goal of the bilingual family and "An imported recipe is saved in the importer's language"

The [goal](stories/cooking/recipes/importing.md#importing-web-pages) says: a bilingual family wants a recipe to keep the words it was written in, so that a grandmother can read it too.
The new [rule](product/cooking/recipes/importing/general.md#an-imported-recipe-is-saved-in-the-importers-language), as requested, saves the translation in place of the original.
Today only an AI import translates, and only when the person ticks the option.

- **Always replace:** the rule stands, and the goal is deleted. The original words are gone, except where the source can still be opened.
- **Let the person choose:** translating becomes an option on the import pages, and the rule says whether it starts switched on.
- **Keep both:** the recipe is shown translated and the original stays readable with it; the rule has to say where.
""")
EOF
python3 -I /tmp/spec.p
... [238 more characters]
````
<details><summary>result, 6782 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:#### Generated subjects are translated when read
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:58:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and dele
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:107:#### Missing translations fall back to English
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:109:A generated meal subject that has no translation in the requested language is returned in US English.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:187:#### List updates don't translate refusals
docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md:8:It is [translated](general.md#an-imported-recipe-is-saved-in-the-importers-language) like any other import.
docs/spec/product/cooking/recipes/importing/general.md:19:Every way of importing translates a recipe written in another language into the language of the person importing, and saves the translation in
docs/spec/product/cooking/recipes/importing/general.md:20:Their language is the one the app is shown in to them; a call to the API that names no language is not translated.
docs/spec/product/cooking/recipes/importing/general.md:21:Translating needs AI: where the group has none enabled, or the translation fails, the recipe is saved in the words it came in and the import d
docs/spec/product/cooking/recipes/importing/general.md:23:### Numbers survive translation
docs/spec/product/cooking/recipes/importing/general.md:25:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as they were.
docs/spec/product/cooking/recipes/importing/general.md:26:A translation that comes back without ingredients and steps is discarded.
docs/spec/product/cooking/recipes/importing/general.md:118:An AI failure is shown as a translated message without the provider's or a library's text.
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:119:The Seed button on the foods and units pages asks for a language, preselected to the interface language, and lists the interf
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:63:#### A seeded plural that is no real translation is left out
docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md:65:A seeded food or 
... [4282 more characters]
````
</details>

**18. Bash** 
````
git diff && git add docs/spec && git commit -q -F - <<'EOF'
docs: specify translation of imported recipes

The spec now says that each import saves a recipe in the language of
the person who imports it. One goal disagrees with this rule.
docs/spec/open.md asks the owner about it.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 4816 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index e651eae..88dd1e7 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -31,9 +31,8 @@ PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
 A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
 A document that cannot be read answers 400 with a message naming the file.
 
-#### An AI import can translate and assigns organizers
+#### An AI import assigns organizers
 
-When a language is asked for and the source is not already in it, the recipe is translated.
 Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
 
 #### A video address is read from its subtitles or audio
@@ -104,11 +103,6 @@ Uploaded images are stored by file name for the import, so of several with the s
 
 An image sent to AI is re-encoded as JPEG at quality 80 with neither side over 2048 pixels.
 
-#### Numbers survive translation
-
-A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
-A translation that comes back without ingredients and steps is discarded.
-
 #### Steps are linked to ingredients and notes
 
 The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one.
diff --git a/docs/spec/product/cooking/recipes/importing/general.md b/docs/spec/product/cooking/recipes/importing/general.md
index 1cbd252..82a5665 100644
--- a/docs/spec/product/cooking/recipes/importing/general.md
+++ b/docs/spec/product/cooking/recipes/importing/general.md
@@ -14,6 +14,17 @@ Ids of users, groups, households, organizers, tools, foods, units and sub-recipe
 A recipe brought in from outside is public only as the importing household's preference for new recipes says.
 The visibility that the source carries is never taken over.
 
+### An imported recipe is saved in the importer's language
+
+Every way of importing translates a recipe written in another language into the language of the person importing, and saves the translation in place of the original.
+Their language is the one the app is shown in to them; a call to the API that names no language is not translated.
+Translating n
... [2316 more characters]
````
</details>

I wrote the translation rule into the spec and committed it with `Code: none (follows)`. No code changed.

**One question for you, in `docs/spec/open.md`:** your request goes against an existing goal, that a bilingual family wants a recipe to keep its original words so a grandmother can read it too. I wrote the rule as you asked and left the goal in place. Please choose: always replace, let the person choose, or keep both. CI stays red until you answer.

What the spec now says beyond your sentence, most consequential first:
- **An imported recipe is saved in the importer's language:** this covers *every* import, including moves from other apps and Mealie's own exports. For large moves that could mean many paid AI requests and a long wait.
- **Same entry:** without AI, or if translation fails, the recipe is saved in its original language. The rule gives no warning to the person. It also applies when the group hasn't turned on AI refinement for non-AI imports.
- **Same entry:** "their language" is the one the app is shown in. An API call that names no language is not translated.
- **Import options are remembered in the browser:** the translate checkbox is gone, so translation is no longer a choice.
- **Numbers survive translation:** this existing AI-import rule now applies to all imports.
- **A pasted Mealie export is imported as it is:** it is now translated too.

No decisions changed.
