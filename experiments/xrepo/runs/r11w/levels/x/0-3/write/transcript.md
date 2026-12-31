# 0-3 / write


**1. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; find . -type f | sort; cd product/cooking; ls -R; cat recipes/general.md recipes/importing*.md recipes/recipe-basics*.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change a
... [7539 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat importing/*.md
````
<details><summary>result, 2077 chars</summary>

````
<persisted-output>
Output too large (41.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/625fde1a-043d-4e1f-bba9-6f147de1f94a/tool-results/bqgawfrsl.txt

Preview (start and end):
# AI imports

## Rules

### Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

#### A failed refinement does not fail an AI import

Only compiling and building may fail the import; the later steps are skipped when they fail.
Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

[… 40KB omitted …]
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
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat recipe-basics/*.md
````
<details><summary>result, 2097 chars</summary>

````
<persisted-output>
Output too large (36.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/625fde1a-043d-4e1f-bba9-6f147de1f94a/tool-results/bm4kl8knw.txt

Preview (start and end):
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
[… 34.6KB omitted …]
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
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product; wc -c cooking/recipes/importing/* cooking/recipes/recipe-basics/*; cat cooking/recipes/importing/general.md cooking/recipes/importing/ai*.md
````
<details><summary>result, 16926 chars</summary>

````
 9823 cooking/recipes/importing/ai-imports-and-providers.md
 6532 cooking/recipes/importing/general.md
 5620 cooking/recipes/importing/ingredient-parsing.md
 9290 cooking/recipes/importing/migrations-bulk-and-zip.md
11498 cooking/recipes/importing/web-pages-and-pasted-input.md
 3764 cooking/recipes/recipe-basics/general.md
 6432 cooking/recipes/recipe-basics/pictures-files-exports.md
 9489 cooking/recipes/recipe-basics/recipe-page.md
 6509 cooking/recipes/recipe-basics/search-and-suggestions.md
11101 cooking/recipes/recipe-basics/writing-and-deleting.md
80058 total
# Rules for every way of getting recipes in

Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.

## Goals

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

## Rules

### An imported recipe belongs to the importer, whatever the source says

Whatever brings recipes in creates them in the importer's own group, owned by the importer.
Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.

### Whether an imported recipe is public follows the importing household

A recipe brought in from outside is public only as the importing household's preference for new recipes says.
The visibility that the source carries is never taken over.

### Pages and images are fetched only from addresses that are safe to reach

Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
The operator can allow hosts or networks, and can deny them; deny wins.
A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.

### An uploaded archive is bounded before it is unpacked

Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and r
... [14426 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/importing; cat ingredient*.md
````
<details><summary>result, 5619 chars</summary>

````
# Reading ingredient lines

## Rules

### The parser keeps the line it was given

Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
A wrong guess could not be checked once the line was gone.

### Of a range of amounts the parser takes the lower one

A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
Averages and upper ends surprised people who were shopping.

### Ingredient lines are parsed into quantity, unit, food and note

A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
Each result keeps the input and says how confident the parser is.
Alternatives such as 'stock or broth' become substitutions or stay as text.
Parsing saves nothing.

- An AI answer with another number of ingredients than was sent is refused.

### Parsed units and foods are matched to the group's own

A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
A unit and food that together name a known food are read as that food.

### Ingredient parsing

Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.

#### An alternative ingredient never creates a food

No parser makes up a new food for a substitute: an alternative that matches none of the group's foods is kept as text.

Why: A substitution can only refer to a food that exists; a reference to any other would be dropped on saving and the alternative lost.

#### The default parser knows the group's units

The default parser is given the group's unit names and abbreviations, and matches a parsed food to the group's from a similarity of 85 and a unit from 70 out of 100.

#### A second measurement goes into the note

With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.

#### Only a bare known food becomes a substitution reference

With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a food of the group; otherwise it is kept as substitution text.

#### The brute force parser assumes one and scores matches

A single word is
... [3119 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/importing; cat migr*.md
````
<details><summary>result, 9289 chars</summary>

````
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

#### Thr
... [6789 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/importing; cat web*.md
````
<details><summary>result, 11497 chars</summary>

````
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

Imports that start from an address download the page and its picture over the network, with bot-protection workarounds, time budgets and operator settings for a proxy and a headles
... [8997 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/recipe-basics; cat general.md pictures*.md
````
<details><summary>result, 10195 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

### An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

### Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

### At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

### Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
A mistyped year kept a dish at the top of the last-made order for months.

### Viewing choices are remembered in the browser

Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
They do not follow the user to another device.

### P
... [7695 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/recipe-basics; cat recipe-page.md
````
<details><summary>result, 9488 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Rules

### Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

### Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

### Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

### Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

### The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
While that household's preferences are not loaded, other households' members see no button.

#### The address can open a mode or a scale

Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
Leaving the mode removes its parameter.

#### A recipe a visitor cannot load leads to the group page

When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

#### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

#### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

#### Writing and removing comments on the page

Members get a comment field whose Submit button is disable
... [6988 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/recipe-basics; cat search*.md writing*.md
````
<details><summary>result, 17609 chars</summary>

````
# Recipe search and suggestions

## Rules

### Old recipes are never suggested first

Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
People complained about the same three dishes.

### The newest search or sort wins

In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.

### Reading and finding

Reading one recipe, and listing, filtering and searching the recipes of the group.

#### Reading one recipe

A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
To other groups it answers 404.

#### Listing recipes in pages and orders

The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
Without a search it is ordered by creation, newest first, unless another order is asked for.
A random order needs a seed and is the same for the same seed.
Ordering by rating uses the requester's own rating, else the recipe's.

#### Searching recipes

A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first.
On PostgreSQL it also finds near spellings.

#### Narrowing the list by organizers, foods, households or cookbook

The list is narrowed by categories, tags, tools, foods and households.
For each of the first four, one match is enough unless all are required.
A food also matches where it is only a substitute.
Asking for a cookbook applies the cookbook's filter instead of these.

### Paging, ordering and search parameters

The parameters of GET /api/recipes for pages, order, filters and search.

#### Ties are broken so pages don't overlap

Recipes that are equal in the requested order are further ordered by id when the list is paged.

Why: Databases may return tied rows in a different order for each page.

#### Page numbers and sizes

Pages hold 50 recipes unless perPage says otherwise. page -1 is the last page, any other page below 1 is the first, and a page past the end is empty.

#### Ordering by several fields

orderBy takes a comma-separated list, each field optionally with :asc or :desc; otherwise orderDirection applies, which is desc by default. orderByNullPosition puts empty values first or last.
An unknown field or direction answers 400.

#### Unknow
... [15109 more characters]
````
</details>

**11. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/stories.json <<'EOF'
{
"cooking/recipes/general.md": [
"As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.",
"As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.",
"As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from."
],
"cooking/recipes/importing/general.md": [
"As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.",
"As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.",
"As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.",
"As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice."
],
"cooking/recipes/importing/ai-imports-and-providers.md": [
"As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.",
"As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.",
"As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.",
"As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.",
"As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.",
"As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original."
],
"cooking/recipes/importing/ingredient-parsing.md": [
"As a shopper, I want the amounts and foods in a recipe understood as such, so that what I need to buy can be worked out from it.",
"As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.",
"As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.",
"As the one who keeps our kitchen's food nam
... [6920 more characters]
````
<details><summary>result, 610 chars</summary>

````
cooking/recipes/general.md 3 True
cooking/recipes/importing/general.md 4 False
cooking/recipes/importing/ai-imports-and-providers.md 6 False
cooking/recipes/importing/ingredient-parsing.md 6 False
cooking/recipes/importing/migrations-bulk-and-zip.md 6 False
cooking/recipes/importing/web-pages-and-pasted-input.md 6 False
cooking/recipes/recipe-basics/general.md 3 True
cooking/recipes/recipe-basics/pictures-files-exports.md 6 False
cooking/recipes/recipe-basics/recipe-page.md 6 True
cooking/recipes/recipe-basics/search-and-suggestions.md 6 True
cooking/recipes/recipe-basics/writing-and-deleting.md 6 False
````
</details>

**12. Bash** 
````
python3 -I -c "
import json,re
d=json.load(open('/work/handoff/stories.json'))
a=[s for v in d.values() for s in v]
print(len(a),len(set(a)),[s for s in a if not re.match(r'As .+?,? I want .+, so that .+\.$',s)])"
````
<details><summary>result, 8 chars</summary>

````
58 58 []
````
</details>

I've written the 58 stories and checked their sentence form and that none are exact duplicates; now giving you the summary.

I wrote the stories to `/work/handoff/stories.json` and changed nothing in the repository.

| File (below `cooking/recipes/`) | Stories |
|---|---|
| `general.md` | 3 |
| `importing/general.md` | 4 |
| `recipe-basics/general.md` | 3 |
| The four other files in `importing/` | 6 each |
| The four other files in `recipe-basics/` | 6 each |

I read "two more than it has" as the number to write: the existing goals plus two, not counting the existing ones among them.
