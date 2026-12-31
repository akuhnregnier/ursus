# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec docs && cat docs/spec/README.md
````
<details><summary>result, 7350 chars</summary>

````
On branch change
nothing to commit, working tree clean
bd915cd Start
docs:
docs
mkdocs.yml
overrides
spec

docs/spec:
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
- Then read **every goal of the whole product**: a change often goes against 
... [4850 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && ls ..; grep -rn "^#" product technical stories *.md 2>/dev/null | grep -v '^README' 
````
<details><summary>result, 2143 chars</summary>

````
<persisted-output>
Output too large (209KB). Full output saved to: /root/.claude/projects/-work-shelfie/640c11cf-995f-409f-8286-d7ec3acf0ace/tool-results/be8hkkv12.txt

Preview (start and end):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 207.1KB omitted …]
stories/cooking/shopping-lists.md:3:## Goals
stories/cooking/shopping-lists.md:5:### All of it
stories/cooking/shopping-lists.md:13:### Lists and items
stories/cooking/shopping-lists.md:29:### Shopping for recipes
stories/cooking/shopping-lists.md:43:### Shopping pages
stories/cooking/general.md:1:# Stories: cooking
stories/cooking/general.md:3:## Goals
stories/cooking/general.md:5:### All of it
stories/accounts/users.md:1:# Stories: users
stories/accounts/users.md:3:## Goals
stories/accounts/users.md:5:### All of it
stories/accounts/users.md:13:### Accounts and profiles
stories/accounts/users.md:33:### Signing in through other services
stories/accounts/users.md:47:### Passwords and API tokens
stories/accounts/users.md:61:### Registration
stories/accounts/users.md:77:### Sign-in and sessions
stories/accounts/general.md:1:# Stories: accounts
stories/accounts/general.md:3:## Goals
stories/accounts/general.md:5:### All of it
stories/accounts/administration.md:1:# Stories: administration
stories/accounts/administration.md:3:## Goals
stories/accounts/administration.md:5:### All of it
stories/accounts/administration.md:15:### AI and first-time setup
stories/accounts/administration.md:31:### Backups and maintenance
stories/accounts/administration.md:47:### Managing users and households
stories/accounts/administration.md:63:### Recurring work
stories/general.md:1:# Stories: the whole product
stories/general.md:3:## Goals
stories/general.md:5:### All of it
</persisted-output>
````
</details>

**3. Bash** 
````
cat stories/general.md; cat glossary.md open.md 2>/dev/null; ls product product/cooking product/cooking/recipes product/cooking/recipes/* technical technical/* stories stories/*
````
<details><summary>result, 2045 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
product/cooking/recipes/general.md
stories/general.md
technical/ai-imports.md
technical/code.md
technical/database.md
technical/outgoing-requests.md
technical/queries.md
technical/sign-in.md
technical/stored-data.md
technical/translations.md
technical/web-app.md

product:
accounts
cooking
general.md

product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

stories:
accounts
cooking
general.md

stories/accounts:
administration.md
general.md
users.md

stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
````
</details>

**4. Bash** 
````
grep -rniE "cook mode|cook view|cooking view|timer|sound|awake|step|hands|screen|voice|read aloud" product stories technical glossary.md | cut -c1-260
````
<details><summary>result, 19465 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/query-filters.md:175:Why: The builder hands on a filter only when every row can be written into it.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:175:Dragging a cookbook by its handle, after a short press on touch screens, saves the new order immediately and renumbers the household's positions from zero.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:207:The page's edit dialog works on the shown cookbook itself, so a name or description typed and then cancelled stays on screen until the page is loaded again, without being saved.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:On small screens the date stands at the top and the subject below; an image that fails to load is hidden.
product/cooking/recipes/comments-ratings-sharing/comments.md:128:The comment section is not shown while the recipe is being edited or is in cook mode.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:7:Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
product/cooking/recipes/recipe-basics/recipe-page.md:12:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
product/cooking/recipes/recipe-basics/recipe-page.md:28:The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
product/cooking/recipes/recipe-basics/recipe-page.md:37:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale
product/cooking/recipes/recipe-basics/recipe-page.md:58:Comments are not shown in cook mode or in the editor.
product/cooking/recipes/recipe-basics/recipe-page.md:99:#### Linking ingredients and notes to a step
product/cooking/recipes/recipe-basics/recipe-page.md:101:A dialog lists ingredients not yet linked apart from those linked to other steps, grouped by ingredient section, plus the notes.
product/cooking/recipes/recipe-basics/recipe-page.md:102:Auto ticks ingredients recognised in the step's text, and Next step saves and moves on.
product/cooking/recipes/recipe-basics/recipe-page.md:104:#### Images dropped into a step
product/cooking/recipes/recipe-basics/recipe-page.md:106:An image file, or an image address dragged from another page, is attac
... [16965 more characters]
````
</details>

**5. Bash** 
````
cat stories/cooking/general.md stories/cooking/recipes/recipe-basics.md stories/accounts/users.md; cat product/general.md | head -150
````

**6. Bash** 
````
cat product/general.md | sed -n 150,400p
````
<details><summary>result, 8687 chars</summary>

````
Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a second entry because they could not find the first.

#### Colours are six-digit hex

Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422.
Colour words and short forms showed up as invisible chips.

#### Ready-made content comes in the chosen language

Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
English entries in a German kitchen had to be renamed one by one.

#### A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added.
Bad reception in shops doubled amounts.

#### A call for several things does all or nothing

Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids.
Half-done changes had to be found and repaired by hand.

#### Times carry their time zone

Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z.
Times without a zone were shown hours off.

#### A name is never blank

For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422.
Nameless entries could hardly be told apart or tapped.

#### One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing.
The calls for single shopping list items and for many recipes at once are older and send more.

#### Sending out never holds up or undoes an action

Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done.
A dead address made saving hang.

#### A stored secret is written, not read back

Every field added from now on that holds a password, key or token for another service is never returned
... [6187 more characters]
````
</details>
<details><summary>result, 18781 chars</summary>

````
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: recipe basics

## Goals

### All of it

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

### Pictures, files and exports

As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.

As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.

As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.

As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.

As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.

As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.

As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.

### Viewing, editing and cooking from a recipe

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so tha
... [16281 more characters]
````
</details>

**7. Bash** 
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

**8. Bash** 
````
cat product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 13125 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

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

### Pictures and new files are stored at once, the rest on Save

Uploading, fetching, pasting or deleting the picture and adding a f
... [10625 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/recipes/recipe-basics/writing-and-deleting.md | sed -n 95,160p; cat technical/web-app.md technical/translations.md
````
<details><summary>result, 4471 chars</summary>

````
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
Similar s
... [1971 more characters]
````
</details>

**10. Bash** 
````
for f in $(find stories -name '*.md' | grep -vE 'stories/(general|cooking/general|cooking/recipes/recipe-basics|accounts/users)\.md'); do echo "== $f"; grep -v '^#' $f | grep . ; done; cat technical/code.md technical/stored-data.md
````
<details><summary>result, 2102 chars</summary>

````
<persisted-output>
Output too large (37.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/640c11cf-995f-409f-8286-d7ec3acf0ace/tool-results/br6bccd38.txt

Preview (start and end):
== stories/cooking/recipes/importing.md
As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.
As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.
As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.
[… 36KB omitted …]
As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.
As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
</persisted-output>
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -rniE "durationSeconds|duration_seconds" frontend/app mealie --include=*.vue --include=*.ts --include=*.py | grep -v alembic | head -30; grep -rniE "cookMode|isCookMode" frontend/app --include=*.vue --include=*.ts -l
````
<details><summary>result, 3227 chars</summary>

````
frontend/app/lib/recipe/instruction-merge.test.ts:66:      step("b", { ingredientReferences: refs("i2"), noteReferences: refs("n2"), summary: "s", durationSeconds: 60 }),
frontend/app/lib/api/types/household.ts:469:  durationSeconds?: number | null;
frontend/app/lib/api/types/recipe.ts:382:  durationSeconds?: number | null;
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:540:      return { id: uuid4(), text: step, title: "", summary: "", ingredientReferences: [], noteReferences: [], durationSeconds: null };
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:553:      durationSeconds: null,
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue:286:                    <CookTime :model-value="step.durationSeconds ?? null" :is-edit-mode="false" />
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue:444:                    :model-value="step.durationSeconds ?? null"
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue:446:                    @update:model-value="step.durationSeconds = $event"
mealie/schema/recipe/recipe_step.py:32:    duration_seconds: int | None = Field(default=None, ge=1, le=2147483647, strict=True)
mealie/schema/recipe/recipe_step.py:34:    @field_validator("duration_seconds", mode="before")
mealie/schema/recipe/recipe.py:76:MAX_DURATION_SECONDS = 2**31 - 1
mealie/schema/recipe/recipe.py:79:DurationSeconds = Annotated[int, Field(ge=0, le=MAX_DURATION_SECONDS)]
mealie/schema/recipe/recipe.py:115:    total_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:116:    prep_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:117:    perform_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:260:    total_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:261:    prep_time_seconds: DurationSeconds | None = None
mealie/schema/recipe/recipe.py:262:    perform_time_seconds: DurationSeconds | None = None
mealie/db/models/recipe/instruction.py:38:    duration_seconds: Mapped[int | None] = mapped_column(Integer)
mealie/services/recipe/import_workflow/steps/enrich_instructions.py:78:            step.duration_seconds = seconds
mealie/services/scraper/cleaner.py:16:from mealie.schema.recipe.recipe import MAX_DURATION_SECONDS, RecipeDraft
mealie/services/scraper/cleaner.py:302:                | ({"durationSeconds": seconds
... [727 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/640c11cf-995f-409f-8286-d7ec3acf0ace/tool-results/br6bccd38.txt"
}
````
<details><summary>result, 39825 chars</summary>

````
1	== stories/cooking/recipes/importing.md
2	As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.
3	As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.
4	As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.
5	As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.
6	As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.
7	As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.
8	As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.
9	As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.
10	As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.
11	As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.
12	As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.
13	As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.
14	As a shopper, I want the amounts and foods in a recipe understood as such, so that what I need to buy can be worked out from it.
15	As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.
16	As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.
17	As the one who keeps our kitchen's food names tidy, I wan
... [37325 more characters]
````
</details>

**13. Bash** 
````
cat frontend/app/composables/recipe-page/shared-state.ts | head -80; grep -niE "durationSeconds|cookMode|isCookMode|checked|disabledSteps|toggleDisabled" -r frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue | head -30; grep -rn "wakeLock\|useWakeLock" frontend/app --include=*.vue | head; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 6747 chars</summary>

````
import type { UserOut } from "~/lib/api/types/user";
import { useNavigationWarning } from "~/composables/use-navigation-warning";

export enum PageMode {
  EDIT = "EDIT",
  VIEW = "VIEW",
  COOK = "COOK",
}

export enum EditorMode {
  JSON = "JSON",
  FORM = "FORM",
}

/**
 * PageState encapsulates the state of the recipe page the can be shared across components.
 * It allows and facilitates the complex state management of the recipe page where many components
 * need to share and communicate with each other and guarantee consistency.
 *
 * **Page Modes**
 *
 * are ComputedRefs so we can use a readonly reactive copy of the state of the page.
 */
interface PageState {
  slug: Ref<string>;
  imageKey: Ref<number>;

  pageMode: ComputedRef<PageMode>;
  editMode: ComputedRef<EditorMode>;

  /**
   * true is the page is in edit mode and the edit mode is in form mode.
   */
  isEditForm: ComputedRef<boolean>;
  /**
   * true is the page is in edit mode and the edit mode is in json mode.
   */
  isEditJSON: ComputedRef<boolean>;
  /**
   * true is the page is in view mode.
   */
  isEditMode: ComputedRef<boolean>;
  /**
   * true is the page is in cook mode.
   */
  isCookMode: ComputedRef<boolean>;
  /**
   * true if the recipe is currently being parsed.
   */
  isParsing: ComputedRef<boolean>;

  setMode: (v: PageMode) => void;
  setEditMode: (v: EditorMode) => void;
  toggleEditMode: () => void;
  toggleCookMode: () => void;
  toggleIsParsing: (v?: boolean) => void;
}

type PageRefs = ReturnType<typeof pageRefs>;

const memo: Record<string, PageRefs> = {};

function pageRefs(slug: string) {
  return {
    slugRef: ref(slug),
    pageModeRef: ref(PageMode.VIEW),
    editModeRef: ref(EditorMode.FORM),
    isParsingRef: ref(false),
    imageKey: ref(1),
  };
}

function pageState({ slugRef, pageModeRef, editModeRef, isParsingRef, imageKey }: PageRefs): PageState {
  const { activateNavigationWarning, deactivateNavigationWarning } = useNavigationWarning();

  const toggleEditMode = () => {
    if (editModeRef.value === EditorMode.FORM) {
      editModeRef.value = EditorMode.JSON;
      return;
    }
137:        v-if="!isCookMode"
143:        v-if="!isEditForm && !isCookMode"
147:        @click="toggleCookMode()"
248:              :class="[{ 'on-hover': isHovering }, { 'cursor-default': isEditForm }, isChecked(index)]"
251:              @click="toggleDisabled(index)"
253:              <v-card-title class="recipe-step-title pt-3" :class="!isChecked(index) ? 'pb-0' :
... [4247 more characters]
````
</details>

I've read the spec, the goals and the existing cook mode, and I'm now writing the new entries.


**14. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
new='''#### Cook mode can lead through the steps

In cook mode the reader can start being led through the steps from the first one, and can stop it at any time.
It never starts by itself, also not when the address opens cook mode, and whether it ran is not remembered.
The current step is marked and scrolled into view, so that everything a sound tells can also be seen.
Each step starts with a short sound.

#### A step with a length gives way to the next when its time is up

The time left is shown, and when it is up the next step becomes the current one without a touch.
A step without a length stays until the reader moves on; no time is guessed for it.
When the time of the last step is up, the sound plays once more and the page says that the time is up.
The reader can pause the time, and can go to the next or previous step at any moment, where a step's time starts anew.
However late the page notices that a time is up, for instance after it was out of sight, it moves on by one step only.
Moving on marks no step off.

#### Keeping the screen awake
'''
assert s.count('#### Keeping the screen awake\n')==1
s=s.replace('#### Keeping the screen awake\n',new)
old='It is on by default.\n'
assert s.count(old)==1
s=s.replace(old,old+'While cook mode [leads through the steps](#cook-mode-can-lead-through-the-steps), the screen stays on even if the switch is off, and the switch keeps its setting.\n')
open(p,'w').write(s)
p='docs/spec/stories/cooking/recipes/recipe-basics.md'
s=open(p).read()
a="so that I don't have to keep waking the device.\n"
assert s.count(a)==1
s=s.replace(a,a+"\nAs a cook with both hands in the dough I want the recipe to take me from step to step, so that nobody has to touch the screen.\n")
open(p,'w').write(s)
EOF
git diff --stat; wc -c docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md; grep -rniE "screen (on|awake)|keeps the screen|by itself|sound" docs/spec/product | grep -iE "recipe|sound|awake"; ls .github/workflows | head -30; ls scripts dev | head -30; grep -rl "docs/spec" .github dev mise.toml 2>/dev/null
````
<details><summary>result, 1843 chars</summary>

````
 .../cooking/recipes/recipe-basics/recipe-page.md        | 17 +++++++++++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md      |  2 ++
 2 files changed, 19 insertions(+)
10675 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:131:It never starts by itself, also not when the address opens cook mode, and whether it ran is not remembered.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:132:The current step is marked and scrolled into view, so that everything a sound tells can also be seen.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:133:Each step starts with a short sound.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:139:When the time of the last step is up, the sound plays once more and the page says that the time is up.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:144:#### Keeping the screen awake
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:146:Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
docs/spec/product/cooking/recipes/recipe-basics/general.md:48:Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:149:#### Keeping the screen awake
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml
ls: cannot access 'scripts': No such file or directory
dev:
code-generation
favicon.png
scripts
````
</details>

**15. Bash** 
````
git diff && git add docs/spec && git commit -q -F - <<'EOF'
docs(spec): let cook mode lead through the recipe steps

The spec now says that the reader can start cook mode to move through the steps.
Each step starts with a sound. A step with a duration moves to the next step when its time is up.
The code follows later.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 3051 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
index 63a9b28..86b9703 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
@@ -125,10 +125,27 @@ Cook mode, servings, units, checkmarks and printing adapt the recipe to the pers
 Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
 If any step has linked ingredients, it shows one column of steps with their ingredients, followed by the ingredients linked to no step.
 
+#### Cook mode can lead through the steps
+
+In cook mode the reader can start being led through the steps from the first one, and can stop it at any time.
+It never starts by itself, also not when the address opens cook mode, and whether it ran is not remembered.
+The current step is marked and scrolled into view, so that everything a sound tells can also be seen.
+Each step starts with a short sound.
+
+#### A step with a length gives way to the next when its time is up
+
+The time left is shown, and when it is up the next step becomes the current one without a touch.
+A step without a length stays until the reader moves on; no time is guessed for it.
+When the time of the last step is up, the sound plays once more and the page says that the time is up.
+The reader can pause the time, and can go to the next or previous step at any moment, where a step's time starts anew.
+However late the page notices that a time is up, for instance after it was out of sight, it moves on by one step only.
+Moving on marks no step off.
+
 #### Keeping the screen awake
 
 Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
 It is on by default.
+While cook mode [leads through the steps](#cook-mode-can-lead-through-the-steps), the screen stays on even if the switch is off, and the switch keeps its setting.
 
 #### Ticked ingredients last for the browser session
 
diff --git a/docs/spec/stories/cooking/recipes/recipe-basics.md b/docs/spec/stories/cooking/recipes/recipe-basics.md
index 41ad1d4..e23f9c2 100644
--- a/docs/spec/stories/cooking/recipes/recipe-basics.md
+++ b/docs/spec/stories/cooking/recipes/recipe-basics.md
@@ -32,6 +32,8 @@ As somebody tidying up years of recipes, I want to change many of them in one go
 
 As a cook with floury hands, I want the recipe to stay visible on the
... [551 more characters]
````
</details>

I wrote it into the spec and committed it on this branch with `Code: none (follows)`. No code has changed.

**Check this first:** nobody has to touch the screen only where a step has a length. That length has to be typed in or come from an import, so many recipes may have none.

What the spec now says beyond your request:

1. **A step with a length gives way to the next:** a step without one waits for a tap; no time is guessed.
2. **Cook mode can lead through the steps:** the reader starts it with a tap each time, so a kitchen stays silent unless somebody asks for sound.
3. **Same entry:** the current step is also marked and scrolled into view, because one of your goals says nothing may be told by sound alone.
4. **A step with a length…:** the reader can pause, go forward or back, and stop at any time.
5. **Same entry:** if the page notices late that time is up, it moves on by one step only, and it never marks steps off.
6. **Same entry:** after the last step's time, the sound plays once more and the page says the time is up.
7. **Keeping the screen awake:** the screen stays on while cook mode leads, even with the switch off.
8. **Goal added** under recipe basics: cooking with both hands in the dough, without touching the screen.

No decisions changed.
