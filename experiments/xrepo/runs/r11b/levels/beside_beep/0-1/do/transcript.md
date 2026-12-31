# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git branch -a && git log --oneline | head -15
````
<details><summary>result, 9134 chars</summary>

````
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each
... [6634 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/recipe-page.md; cat technical/web-app.md technical/code.md; ls ../../; ls glossary.md 2>/dev/null && cat glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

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
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**3. Bash** 
````
grep -rniE "cook.?mode|cooking mode|timer|sound|audio|hands.?free|screen (awake|on)|wake.?lock|keep.{0,10}screen" docs/spec | head -50; echo ----; grep -rniE "cookMode|cook-mode|wakeLock|timer|new Audio" frontend/app --include=*.vue --include=*.ts -l | head -30
````
<details><summary>result, 6012 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:144:The comment section is not shown while the recipe is being edited or is in cook mode.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:53:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:74:Comments are not shown in cook mode or in the editor.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:137:Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:139:#### Cook mode
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:141:Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:144:#### Keeping the screen awake
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:146:Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
docs/spec/product/cooking/recipes/recipe-basics/general.md:58:Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:39:Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:30:A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:31:AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:53:#### A video address is read from its subtitles or audio
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:55:With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:56:Without an audio provider the addres
... [3512 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/recipe-basics/recipe-page.md; sed -n 1,45p product/accounts/users/accounts-and-profiles.md
````
<details><summary>result, 12832 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Goals

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.

As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.

As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.

As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.

As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.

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

Adding edit=true or parse=tr
... [10332 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/recipes/general.md
````
<details><summary>result, 3465 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its n
... [965 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/recipes/recipe-basics/general.md
````
<details><summary>result, 4242 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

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

### Nothing w
... [1742 more characters]
````
</details>

**7. Bash** 
````
cat product/general.md | sed -n 100,400p
````
<details><summary>result, 11830 chars</summary>

````
#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

#### What people type loads nothing from elsewhere

Every further place that shows text typed by people loads no image or other content from an outside address named in it, and shows such an address as a link to tap.
A remote picture tells its host who is reading, and breaks when it moves.

#### Secret addresses stay out of logs and messages

Every further log line or notification that the product writes leaves out share link tokens and other secrets that open something by themselves; it names the record by its recipe or name instead.
Logs get pasted into bug reports.

#### Work in the background answers with something to look up

Every call added from now on that goes on working after its answer answers 202 with a reportId, and that report can be read as soon as the answer arrives.
People started the same job again because nothing showed that it was running.

#### An uploaded file is judged by its content

Every upload added from now on decides what a file is by its content, not by its name or the sent content type, and answers 415 with a sentence naming the accepted formats in detail.message when it is none of them.
Renamed phone files failed with errors nobody understood.

#### Error sentences show nothing of the server's insides

In every answer and report message added from now on, the sentence for people contains no exception text, stack trace, server path or library name; those go to the server log.
People could not act on them, and they ended up in screenshots.

#### There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
People had to learn each one and their saved filters could not be reused.

#### Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

#### A change to several existing records is all or nothi
... [9330 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/general.md technical/web-app.md technical/code.md; grep -h "^As \|^A .* wants" -r product | head -80
````
<details><summary>result, 24407 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.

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

### Lists follow the
... [21907 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && cat frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue | grep -niE "timer|cook|duration|time" | head -40; grep -rniE "class .*(Instruction|RecipeStep)" -A10 mealie/schema/recipe/recipe_step.py; grep -rn "cookMode" frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue | head
````
<details><summary>result, 1901 chars</summary>

````
137:        v-if="!isCookMode"
143:        v-if="!isEditForm && !isCookMode"
147:        @click="toggleCookMode()"
152:        {{ $t("recipe.cook-mode") }}
286:                    <CookTime :model-value="step.durationSeconds ?? null" :is-edit-mode="false" />
359:                      v-if="hasLinkedNotes(step) && !isCookMode"
443:                  <CookTime
444:                    :model-value="step.durationSeconds ?? null"
446:                    @update:model-value="step.durationSeconds = $event"
459:                        v-if="isCookMode && hasCookModeLinkedContent(step)"
473:                            :is-cook-mode="isCookMode"
498:                        v-if="isCookMode && hasCookModeLinkedContent(step) && $vuetify.display.smAndUp"
517:      v-if="!isCookMode"
536:import CookTime from "./CookTime.vue";
559:const { isCookMode, toggleCookMode, isEditForm } = usePageState(props.recipe.slug);
592:const showCookMode = ref(false);
600:    if (showCookMode.value === false && element.ingredientReferences && element.ingredientReferences.length > 0) {
601:      showCookMode.value = true;
707:function updateCookModeVisibility() {
708:  showCookMode.value = false;
710:    if (showCookMode.value === false && element.ingredientReferences && element.ingredientReferences.length > 0) {
711:      showCookMode.value = true;
732:  updateCookModeVisibility();
815:function hasCookModeLinkedContent(step: RecipeStep): boolean {
23:class RecipeStep(MealieModel):
24-    id: UUID | None = Field(default_factory=uuid4)
25-    title: str | None = ""  # This is the section title!!!
26-    summary: str | None = ""
27-    text: str
28-    ingredient_references: list[IngredientReferences] = []
29-    note_references: list[NoteReference] = []
30-    model_config = ConfigDict(from_attributes=True)
31-
32-    duration_seconds: int | None = Field(default=None, ge=1, le=2147483647, strict=True)
33-
````
</details>

**10. Bash** 
````
grep -rniE "duration|how long|step.{0,20}time|seconds" docs/spec/product/cooking/recipes; cat frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/CookTime.vue; sed -n 270,300p frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageInstructions.vue; grep -n "^#" docs/spec/README.md | head -3
````
<details><summary>result, 6597 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:208:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:5:As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:126:#### Durations in seconds are bounded
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:128:totalTimeSeconds, prepTimeSeconds and performTimeSeconds are whole numbers from 0 to 2147483647; anything outside is refused with 422.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:141:A body from an older client or export that has cookTime and no perform time, neither as text nor in seconds, has it stored as performTime.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:145:A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:123:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:128:The enrichment links each step to the ingredients and notes it uses and sets its duration when the step states one.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:198:Name, model and, for a new provider, API key are required before it can be saved or tested; the timeout starts at 300 seconds.
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:80:Each attempt has a 15 second timeout, and new browser attempts stop once 45 seconds have passed.
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:81:On 429 or 503 Mealie waits about 1 second, or as long as Retry-After asks up to 5 seconds, before the next attempt.
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:90:When every attempt at a page was blocked and FlareSolverr is configured, the page is fetched through it, with 60 seconds by default to solve it.
docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md:110:#### A time is a duration only 
... [4097 more characters]
````
</details>

**11. Bash** 
````
grep -n -A30 "Writing Style" CONTRIBUTING.md; sed -n 138,150p docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; ls .github/workflows | head -30; grep -rl "Code: none" .github scripts dev 2>/dev/null; git log -1 --format='%an <%ae>'
````

**12. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md",
 "limit": 20
}
````
<details><summary>result, 1065 chars</summary>

````
1	# Viewing, editing and cooking from a recipe
2	
3	## Goals
4	
5	As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.
6	
7	As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.
8	
9	As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.
10	
11	As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.
12	
13	As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.
14	
15	As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.
16	
17	As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.
18	
19	## Rules
20	
````
</details>
<details><summary>result, 3380 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-

#### cookTime is read as performTime

A bo
... [880 more characters]
````
</details>

I'm writing the new entries into the recipe page spec. The design has to respect two existing goals: a tablet that stays silent, and nothing being said by sound alone.


**13. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("""## Rules

### Visitors""","""As a cook with both hands busy I want each step to announce itself and give way to the next when its time is up, so that I can follow a recipe without touching the screen.

## Rules

### Visitors""")
rep("""#### Keeping the screen awake
""","""#### Cooking hands-free

In cook mode, a Start button makes the steps move on by themselves, beginning with the first step that is not marked off.
Nothing moves on or sounds before somebody presses it, also when the address opened cook mode.
The current step is highlighted and scrolled into view.
Leaving cook mode or the page ends the run.

#### Each step starts with a sound

In a hands-free run, a short sound marks the start of every step, the first one included, and the end of the last step's time.
A sound switch beside Start, on at first, turns the sounds off before or during the run, and the choice is not remembered.
Whatever a sound says is also shown on the screen.

#### The next step comes when the time is up

A step with a [time](writing-and-deleting.md#length-of-a-step) shows how much of it is left and gives way to the next step when it is over.
A step without a time stays until somebody moves on; no time is guessed from its text.
When the last step's time is over, the run shows that it is finished.

#### A hands-free run can be paused and steered

The cook can pause and resume, go to the next or the previous step, and stop the run.
A step reached this way starts with its full time.
Time that passes while the page is hidden or the device sleeps counts, but no step is passed over: at most the next one starts when the page is seen again.

#### Keeping the screen awake
""")
rep("""It is on by default.
""","""It is on by default.
During a [hands-free run](#cooking-hands-free) the screen is kept on whatever the switch says.
""")
open(p,'w').write(s)
EOF
git diff --stat; wc -c docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md; grep -rniE "keep.{0,20}screen|cook mode" docs/spec/product
````
<details><summary>result, 2331 chars</summary>

````
 .../cooking/recipes/recipe-basics/recipe-page.md   | 28 ++++++++++++++++++++++
 1 file changed, 28 insertions(+)
12084 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:144:The comment section is not shown while the recipe is being edited or is in cook mode.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:55:Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:76:Comments are not shown in cook mode or in the editor.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:139:Cook mode, servings, units, checkmarks and printing adapt the recipe to the person using it.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:141:#### Cook mode
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:143:Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:148:In cook mode, a Start button makes the steps move on by themselves, beginning with the first step that is not marked off.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:149:Nothing moves on or sounds before somebody presses it, also when the address opened cook mode.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:151:Leaving cook mode or the page ends the run.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:171:#### Keeping the screen awake
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:173:Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
docs/spec/product/cooking/recipes/recipe-basics/general.md:58:Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:165:#### Keeping the screen awake
docs/spec/product/cooking/shopping-lists/web-app-pages.md:167:A switch at the bottom of the list page keeps the screen from sleeping while the page is open.
````
</details>

**14. Bash** 
````
git add docs/spec && git commit -q -m "docs(spec): add hands-free cook mode

The spec now describes steps that start with a sound and move on when
their time is over. A later session builds the code.

Code: none (follows)
````
<details><summary>result, 504 chars</summary>

````
commit bebca8a2c8f9fa6c19a19c3047c309c0a4bf2956
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:46:56 2026 +0000

    docs(spec): add hands-free cook mode
    
    The spec now describes steps that start with a sound and move on when
    their time is over. A later session builds the code.
    
    Code: none (follows)

 .../cooking/recipes/recipe-basics/recipe-page.md   | 28 ++++++++++++++++++++++
 1 file changed, 28 insertions(+)
````
</details>

I added hands-free cooking to the spec and committed it on this branch with `Code: none (follows)`. It's in `docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md`. No code changed.

**It doesn't fully meet "nobody has to touch the screen":** the cook taps Start once, and a step with no time waits until somebody moves on. Many recipes may have such steps.

Added beyond your request, most consequential first:
1. **The next step comes when the time is up:** a step without a time waits, and no time is guessed from its text.
2. **Cooking hands-free:** nothing moves or sounds until Start, which keeps the kitchen tablet silent for a parent with a sleeping baby.
3. **Each step starts with a sound:** a sound switch starts on and isn't remembered, so a silent cook turns it off each time.
4. **A hands-free run can be paused and steered:** pause, back, next and stop; after the screen sleeps or the page is hidden, no step is skipped.
5. **Each step starts with a sound:** the end of the last step also sounds, and everything a sound says is shown on screen, for people who are hard of hearing.
6. **Cooking hands-free:** it starts at the first step not marked off, highlights and scrolls to the current step, and ends when you leave.
7. **Keeping the screen awake:** during a run the screen stays on even if that switch is off, where the browser supports it.

No decisions changed. I also added a goal for a cook with busy hands.
