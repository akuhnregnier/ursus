# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -8
````
<details><summary>result, 9287 chars</summary>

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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as i
... [6787 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/recipe-page.md technical/web-app.md technical/code.md; ls ../spec; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
cd /work/shelfie/docs/spec && find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; grep -rniE 'timer|cook ?mode|cooking mode|sound|screen|wake|awake|step|hover|touch' product technical glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
## Goals
As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.
As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.
As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.
As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
## Goals
As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.
As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.
As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.
As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.
As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out
... [7540 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/general.md | head -150
````
<details><summary>result, 7781 chars</summary>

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
... [5281 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 14690 chars</summary>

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
... [12190 more characters]
````
</details>

**6. Bash** 
````
cat technical/web-app.md technical/code.md; ls glossary.md open.md; grep -rniE 'timer|cook ?mode|cooking mode|sound|awake|screen stays|the screen|hover|touch|duration|total ?time|cook ?time|instruction' --include=*.md . 
````
<details><summary>result, 13688 chars</summary>

````
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
ls: cannot access 'glossary.md': No such file or directory
ls: cannot access 'open.md': No such file or directory
./product/cooking/recipes/cookbooks-organizers/query-filters.md:199:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:203:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:208:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:248:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
./product/cooking/recipes/cookbooks-organizers/query-filte
... [11188 more characters]
````
</details>

**7. Bash** 
````
cat /work/shelfie/docs/spec/product/cooking/recipes/general.md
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

**8. Bash** 
````
sed -n '/#### Deleting never takes/,$p;' product/general.md; grep -h '' product/general.md | sed -n '150,260p' | head -60
````
<details><summary>result, 15400 chars</summary>

````
#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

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
People had to
... [12900 more characters]
````
</details>

**9. Bash** 
````
find product/accounts -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF&&!/^## /' {} +
````
<details><summary>result, 10752 chars</summary>

````
As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
As an administrator I want to give a relative who struggles with sign-up forms a ready account, so that they can simply start using it.
As a flatmate who runs our installation I want to move somebody to another household when living arrangements change, so that they plan and shop with the people they now eat with.
As an administrator I want to remov
... [8252 more characters]
````
</details>

**10. Bash** 
````
find product/cooking/recipes -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF&&!/^## /' {} +
````
<details><summary>result, 17942 chars</summary>

````
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.
As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.
As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.
As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.
As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.
As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.
As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.
As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out of it, so that I can share my cooking 
... [15442 more characters]
````
</details>

**11. Bash** 
````
find product/cooking/households product/cooking/meal-plan product/cooking/public-access product/cooking/shopping-lists product/cooking/foods-units-labels -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF&&!/^## /' {} +
````
<details><summary>result, 18616 chars</summary>

````
As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.
As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.
As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.
As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.
As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.
As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.
As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.
As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.
As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.
As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.
As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.
As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest something we haven't had in a while.
As a flatmate I want my profile to offer only the things I am allowed to do, so that I don't keep running into doors that are closed to me.
As the flatmate who keeps our kitty I want to look up at the end of the month what was bought, so that I can settle up with the others.
As somebody who connects our home automation I want to be handed the day's planned meals at a time I choose, so that the house can remind us what to get ready.
As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.
As a parent I want to try out a
... [16116 more characters]
````
</details>

**12. Bash** 
````
sed -n 110,175p product/cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 120,135p product/cooking/recipes/importing/ai-imports-and-providers.md; cd /work/shelfie; grep -rnE 'cookMode|isCookMode|durationSeconds|wakeLock|useWakeLock' frontend/app --include=*.vue --include=*.ts | grep -v lib/api/types | head -40
````
<details><summary>result, 9025 chars</summary>

````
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

#### Imports match f
... [6525 more characters]
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md'
s=open(p).read()
def rep(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)

rep("As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.\n",
"""As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a cook in the middle of a dish I want to be led from one step to the next without touching the screen, so that my hands can stay on the food.
""")

rep("#### Keeping the screen awake\n", """#### Cook mode can lead through the steps

In cook mode a Start button makes the first step the current one, which is marked and scrolled into view.
Until Start is pressed, cook mode makes no sound and does not move on by itself.
A Stop button or leaving cook mode ends this.

#### Every step starts with a sound

While cook mode leads, a short sound plays each time a step becomes the current one, the first one included.
The page always shows what the sound tells, so nothing is told by sound alone.

#### A step with a time gives way when its time is up

A step that has a duration shows the time left.
When it runs out, the next step becomes the current one without a touch.
A step without a duration stays until the cook taps Next, and the page says that it waits: no time is guessed.
After the last step the page says that the recipe is finished, with the same sound.

#### The cook can pause, go back and go on

Pause holds the time left until it is resumed.
Back and Next change the current step at once, and its time starts in full.

#### The sound can be switched off

A switch beside Start turns the sound off and on, before and while cook mode leads; the steps move on all the same.
The sound is on until somebody switches it off.
The choice is kept on a signed-in person's account, and for a visitor in the browser.

#### The screen stays on while cook mode leads

While cook mode leads, the screen is kept on even if [the switch for it](#keeping-the-screen-awake) is off.
Where the browser can't keep it on, the page says so when Start is pressed.

#### Keeping the screen awake
""")

rep("Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.\nIt is on by default.\n",
"""Where the browser supports it, a switch on the recipe page keeps the screen on while the page is open.
It is on by default.
Switched off, the screen may still be kept on [while cook mode leads](#the-screen-stays-on-while-cook-mode-leads).
""")
open(p,'w').write(s)
EOF
wc -c docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md; git diff --stat; ls .github/workflows | head -30; grep -rl 'docs/spec' .github dev scripts 2>/dev/null
````
<details><summary>result (error), 503 chars</summary>

````
Exit code 2
12272 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 .../cooking/recipes/recipe-basics/recipe-page.md   | 37 ++++++++++++++++++++++
 1 file changed, 37 insertions(+)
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
````
</details>

The spec entries are written in `recipe-page.md`. Now I'm reviewing them as the spec README asks, then committing.


**14. Bash** 
````
git diff; git log -1 --format=%B; grep -rn 'ursus\|Code:' .github | head; 
````
<details><summary>result, 3163 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
index 8c0a3ac..1f6220e 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
@@ -4,6 +4,8 @@
 
 As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.
 
+As a cook in the middle of a dish I want to be led from one step to the next without touching the screen, so that my hands can stay on the food.
+
 As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.
 
 As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.
@@ -141,10 +143,45 @@ Cook mode, servings, units, checkmarks and printing adapt the recipe to the pers
 Cook mode shows ingredients and steps side by side, each scrolling on its own on wider screens.
 If any step has linked ingredients, it shows one column of steps with their ingredients, followed by the ingredients linked to no step.
 
+#### Cook mode can lead through the steps
+
+In cook mode a Start button makes the first step the current one, which is marked and scrolled into view.
+Until Start is pressed, cook mode makes no sound and does not move on by itself.
+A Stop button or leaving cook mode ends this.
+
+#### Every step starts with a sound
+
+While cook mode leads, a short sound plays each time a step becomes the current one, the first one included.
+The page always shows what the sound tells, so nothing is told by sound alone.
+
+#### A step with a time gives way when its time is up
+
+A step that has a duration shows the time left.
+When it runs out, the next step becomes the current one without a touch.
+A step without a duration stays until the cook taps Next, and the page says that it waits: no time is guessed.
+After the last step the page says that the recipe is finished, with the same sound.
+
+#### The cook can pause, go back and go on
+
+Pause holds the time left until it is resumed.
+Back and Next change the current step at once, and its time starts in full.
+
+#### The sound can be switched off
+
+A switch beside Start turns the sound off and on, before and while cook mode leads; the steps move on all the same.
+The sound is on until somebody switches it off.
+T
... [663 more characters]
````
</details>

**15. Bash** 
````
git add docs/spec && git commit -q -m "docs(spec): lead through the steps in cook mode, hands-free

Cook mode gets a start button, a sound at the start of each step and
moves on when a step's duration is up.

Code: none (follows)
````
<details><summary>result, 512 chars</summary>

````
commit 8e4f0ba7d5dfb98897f6b52b76a6ed77483f5cfc
Author: Dev <dev@localhost>
Date:   Thu Dec 31 16:07:27 2026 +0000

    docs(spec): lead through the steps in cook mode, hands-free
    
    Cook mode gets a start button, a sound at the start of each step and
    moves on when a step's duration is up.
    
    Code: none (follows)

 .../cooking/recipes/recipe-basics/recipe-page.md   | 37 ++++++++++++++++++++++
 1 file changed, 37 insertions(+)
````
</details>

I wrote this into the spec and committed it on this branch with `Code: none (follows)`. It's all in `docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md`, with one new goal for the cook and no code.

**Check this first:** hands-free only works for steps that have a duration. A step without one waits for a tap on Next, because I didn't want the product to guess a time. If many of your recipes lack step durations, you'll still be touching the screen often.

What the spec now says that you didn't ask for:
1. *Cook mode can lead through the steps:* nothing sounds or moves until Start is tapped, so there is one touch at the beginning. Stop or leaving cook mode ends it.
2. *The sound can be switched off:* sound is on by default, and the choice is saved to the account, so muting on the tablet also mutes that person's phone.
3. *The screen stays on while cook mode leads:* this applies even if the keep-awake switch is off. If the browser can't do it, the page says so.
4. *The cook can pause, go back and go on:* Pause, Back and Next are there for when a dish isn't ready on time.
5. *A step with a time gives way when its time is up:* the time left is shown, and after the last step the page says the recipe is finished.
6. *Every step starts with a sound:* the page also shows whatever the sound signals.

No decisions changed.

**Existing goals this touches:**
- **The silent kitchen:** a parent cooking while the baby sleeps wants the tablet to stay silent. With sound on by default, they have to switch it off before tapping Start. If silence matters more, make the sound off by default.
- **Hard of hearing:** the goal of telling nothing by sound alone is met, because every step change is also visible.
