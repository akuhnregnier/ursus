# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -10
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

**2. Grep** 
````
{
 "pattern": "comment",
 "path": "/work/shelfie/docs/spec",
 "-i": true,
 "output_mode": "content"
}
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (21KB). Full output saved to: /root/.claude/projects/-work-shelfie/6f3bc240-de02-4607-842e-21cd1b756d3b/tool-results/toolu_017tcoQVszWAQ8aUudadbM1n.txt

Preview (first 2KB):
docs/spec/product/accounts/administration/ai-and-first-time-setup.md:116:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
docs/spec/product/accounts/administration/managing-users-and-households.md:143:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
docs/spec/product/accounts/users/registration.md:70:private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
docs/spec/product/cooking/general.md:211:Comments that stand directly under a recipe are the one exception, they are meant for its readers.
docs/spec/product/cooking/households/preferences-and-profile.md:51:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
docs/spec/product/cooking/households/preferences-and-profile.md:65:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
docs/spec/product/cooking/households/preferences-and-profile.md:92:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
docs/spec/product/cooking/households/preferences-and-profile.md:154:#### Household switches comments off
docs/spec/product/cooking/households/preferences-and-profile.md:156:While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'comment|kommentar|discuss|remark' . | grep -v 'comments-ratings-sharing/comments.md:' | cut -c1-600
````
<details><summary>result, 12585 chars</summary>

````
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:67:Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:119:#### Visitors see commenters
./product/cooking/recipes/comments-ratings-sharing/share-links.md:121:The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenters.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:200:#### Comments on the shared page
./product/cooking/recipes/comments-ratings-sharing/share-links.md:202:The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's hous
... [10085 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/comments.md product/cooking/recipes/comments-ratings-sharing/general.md; ls; cat glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
# Comments

## Goals

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

## Rules

### Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
Deeper ones can't be read on a phone.

### Comments are left out of print

The comment section of a recipe page is not printed.

### Recipe comments

Written remarks on a recipe.

#### Comment: a text a user wrote on a recipe

A comment belongs to one recipe and one author and has a text.
The text is stored without surrounding whitespace and is never empty.

#### Writing a comment

When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
For a recipe outside the group the answer is 404 and nothing is stored.

#### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay.
A deleted comment is gone.

#### Switching comments off hides them in the app only

A new recipe takes the household's setting for disabling comments.
Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.

#### Comments stay on the recipe they were written on

A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.

### Comment calls

Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.

#### Answer to a new comment

A new comment is answered with 201 and the stored comme
... [7539 more characters]
````
</details>

**5. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; cat product/general.md product/cooking/general.md
````
<details><summary>result, 2093 chars</summary>

````
<persisted-output>
Output too large (76.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/6f3bc240-de02-4607-842e-21cd1b756d3b/tool-results/bcnkd5xnp.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**6. Bash** 
````
find product -name '*.md' | sort | xargs -I{} awk 'FNR==1{print "=== " FILENAME} /^## /{g=/Goals/; next} g&&NF' {} | head -c 28000
````
<details><summary>result, 28035 chars</summary>

````
=== product/accounts/administration/ai-and-first-time-setup.md
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
=== product/accounts/administration/backups-and-maintenance.md
As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
=== product/accounts/administration/general.md
As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
As an administrator I want to bac
... [25535 more characters]
````
</details>

**7. Bash** 
````
find product -name '*.md' | sort | xargs -I{} awk 'FNR==1{print "=== " FILENAME} /^## /{g=/Goals/; next} g&&NF' {} | tail -c +28001 | head -c 29000
````
<details><summary>result, 23599 chars</summary>

````
aving an account.
As a visitor I want to read what others have said about a dish, so that I can learn from their experience before I cook it.
As a friend of the family I want to pass on the address of a search I made, so that somebody else sees the same selection of dishes.
As a family member who is private by nature I want visitors to see our recipes without seeing who we are, so that sharing food doesn't mean sharing ourselves.
=== product/cooking/recipes/comments-ratings-sharing/comments.md
As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.
=== product/cooking/recipes/comments-ratings-sharing/general.md
As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
=== product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.
As a parent I want the st
... [21099 more characters]
````
</details>

**8. Bash** 
````
find product -name '*.md' | sort | xargs -I{} awk 'FNR==1{print "=== " FILENAME} /^## /{g=/Goals/; next} g&&NF' {} | tail -c +57001
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**9. Bash** 
````
cat product/general.md
````
<details><summary>result, 16906 chars</summary>

````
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
A name that a person gave is taken as it is.

####
... [14406 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/general.md
````
<details><summary>result, 12125 chars</summary>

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
... [9625 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat general.md comments-ratings-sharing/general.md
````
<details><summary>result, 10776 chars</summary>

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
... [8276 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/technical && cat database.md stored-data.md queries.md; grep -n '^##' code.md web-app.md translations.md
````
<details><summary>result, 2085 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
code.md:3:## Decisions
code.md:5:### Generated types and exports follow the schemas
code.md:10:### The permission of every route is listed in one test
web-app.md:3:## Decisions
web-app.md:5:### Household preferences are fetched again on entry
web-app.md:11:### The tab opens before share links are made
web-app.md:17:### Randomize adds the new meal before it removes the old one
web-app.md:21:### Recipe filtering has one list of fields
translations.md:3:## Constraints
translations.md:5:### Only the en-US texts are edited by hand
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/comments-ratings-sharing/comments.md
````
<details><summary>result, 5612 chars</summary>

````
# Comments

## Goals

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

## Rules

### Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
Deeper ones can't be read on a phone.

### Comments are left out of print

The comment section of a recipe page is not printed.

### Recipe comments

Written remarks on a recipe.

#### Comment: a text a user wrote on a recipe

A comment belongs to one recipe and one author and has a text.
The text is stored without surrounding whitespace and is never empty.

#### Writing a comment

When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
For a recipe outside the group the answer is 404 and nothing is stored.

#### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay.
A deleted comment is gone.

#### Switching comments off hides them in the app only

A new recipe takes the household's setting for disabling comments.
Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.

#### Comments stay on the recipe they were written on

A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.

### Comment calls

Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.

#### Answer to a new comment

A new comment is answered with 201 and the stored comment: id, reci
... [3112 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'remark|conversation|chatter|additions?\b|others (have )?sa(y|id)|say about|have said|speak|written to|write to each|people (write|add)|avatar|profile (picture|image)|disableComments|what (people|others|somebody) (else )?wrote|author|wrote|written' . | grep -v 'comments-ratings-sharing/comments.md:' | cut -c1-400
````
<details><summary>result, 17834 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:65:Saved query filters that name the deleted one are not rewritten.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:31:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:69:#### The parsed filter keeps $NOW as written
./product/cooking/recipes/cookbooks-organizers/query-filters.md:71:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:81:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:189:Why: The builder hands on a filter only when every row can be written into it.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:292:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:202:An event shows its author's avatar, date, subject, an icon for its type, its image and its message rendered as Markdown.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:67:Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:202:The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:7:As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
./product/cooking/recipes/comments-
... [15334 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/recipe-basics/general.md cooking/recipes/importing/general.md | sed -n '/## Rules/,$p'; for f in cooking/households/general.md cooking/public-access/general.md; do echo "== $f"; sed -n '/## Rules/,$p' $f; done; sed -n 20,140p cooking/public-access/exploring-public-groups.md | grep -niE 'comment|write|wrote' 
````
<details><summary>result, 13531 chars</summary>

````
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

Uploading, fetching, pasting or deleting the picture and adding a file take effect immediately, also if the edit is then discarded.
Removing a file from the list, like all text and settings changes, counts only a
... [11031 more characters]
````
</details>

**16. Bash** 
````
f() { echo "== $1 $2"; sed -n "$2p" $1; }; R=cooking/recipes; f $R/recipe-basics/recipe-page.md 55,90; f $R/comments-ratings-sharing/share-links.md 55,210; f cooking/households/preferences-and-profile.md 40,170; f cooking/public-access/visitors-in-the-web-app.md 165,200; f $R/importing/migrations-bulk-and-zip.md 45,58; f $R/comments-ratings-sharing/timeline-and-last-made.md 265,290
````
<details><summary>result, 17617 chars</summary>

````
== cooking/recipes/recipe-basics/recipe-page.md 55,90

#### A recipe a visitor cannot load leads to the group page

When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

#### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

#### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

#### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds only blanks.
A Delete button appears on a comment for its author and for admins and deletes without asking.
Comments are not shown in cook mode or in the editor.

### Editing a recipe on its page

The recipe page switches into an editor for the recipe's content, settings, picture and files.

#### Saving from the editor

Save refuses a form that does not validate, such as an empty name.
After success the page returns to reading, and if the name change gave a new slug, the address changes to it.

#### Changing the owner in the editor

The owner field lists users with their household's name.
It is enabled only for the current owner and admins.

#### Only the owner can switch the lock
== cooking/recipes/comments-ratings-sharing/share-links.md 55,210

Any user of the group makes a share link for a recipe of any of its households.
For a recipe of another group the answer is 404.

#### Listing and revoking share links

Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
A revoked link opens nothing.
Links of other groups cannot be read or revoked.

#### Opening a share link shows the recipe

Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.

#### A shared recipe can be downloaded

A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.

#### A shared link's web page describes the recipe

The web page of a valid link carries the recipe's structured data for link previews and importers.
For an unknown or expired link it answers 404 and does not name the recipe.

#### Expired sha
... [15117 more characters]
````
</details>

**17. Bash** 
````
cd /work/shelfie && grep -rniE 'disable_?comments|recipe_disable_comments|disableComments' mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -vE 'alembic|lang/|/types/' | cut -c1-220; echo ----; grep -rliE '\bcomments?\b|RecipeComment' mealie frontend/app | grep -vE 'alembic|lang/|locales|__pycache__|node_modules' ; echo ---; grep -rn '](.*comment' docs/spec
````
<details><summary>result, 3462 chars</summary>

````
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/db/models/group/preferences.py:31:    recipe_disable_comments: Mapped[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/household/preferences.py:40:    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
frontend/app/tests/factories.ts:237:    recipeDisableComments: false,
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:270:  household.value?.preferences?.recipeDisableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue:106:    key: "recipeDisableComments",
----
mealie/routes/recipe/__init__.py
mealie/routes/recipe/comments.py
mealie/routes/spa/__init__.py
mealie/routes/comments/__init__.py
mealie/routes/__init__.py
mealie/schema/recipe/recipe_timeline_events.py
mealie/schema/recipe/recipe_ingredient.py
mealie/schema/recipe/recipe_comments.py
mealie/schema/recipe/__init__.py
mealie/schema/recipe/recipe.py
mealie/schema/static/recipe_keys.py
mealie/db/models/recipe/__init__.py
mealie/db/models/recipe/comment.py
mealie/db/models/recipe/recipe.py
mealie/db/models/users/users
... [962 more characters]
````
</details>

I've read the spec, including every goal. I'm now removing comments from it, including the mentions in other areas, and adding one rule that says they're gone.


**18. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import re,pathlib
def sub(f,old,new,count=1):
    p=pathlib.Path(f); s=p.read_text()
    assert s.count(old)==count,(f,old,s.count(old))
    p.write_text(s.replace(old,new))
def drop(f,head):
    """remove a heading and everything up to the next heading of same or higher level"""
    p=pathlib.Path(f); L=p.read_text().split('\n')
    i=L.index(head); n=len(head)-len(head.lstrip('#'))
    j=i+1
    while j<len(L) and not re.match(r'#{1,%d} '%n,L[j]): j+=1
    rest=L[:i]+L[j:]
    p.write_text('\n'.join(rest).rstrip('\n')+'\n')

G='product/general.md'
sub(G,'\nComments keep their older field user.','')
sub(G,'leaves their comments, timeline events,','leaves their timeline events,')
sub(G,'### In several areas\n\n','''### In several areas

#### There are no comments on recipes

Nobody can write or read a comment on a recipe: no page, call, share link, export or import offers or shows one.
Comments that an earlier version stored are deleted for good by the update, and restoring a backup made before it brings none back.
Backup and export files made before the update stay as they are, with the comments inside.
A recipe zip or pasted export that holds comments is imported without them, and a request that still sends the former setting for disabling comments succeeds and the setting is ignored.
Notes in a recipe's timeline, also those of type comment and the one written with Made this, are not comments in this sense and stay.

''')

C='product/cooking/general.md'
sub(C,'\nComments that stand directly under a recipe are the one exception, they are meant for its readers.','')

R='product/cooking/recipes/general.md'
drop(R,'### Where comments are switched off, nobody writes')
sub(R,'### Remarks from the source become notes, not comments','### Remarks from the source become notes')
sub(R,"in the note's title if there is one, and writes no comments.","in the note's title if there is one.")

D='product/cooking/recipes/comments-ratings-sharing/'
pathlib.Path(D+'comments.md').unlink()
g=D+'general.md'
sub(g,'# Rules for comments, timeline, ratings and share links','# Rules for timeline, ratings and share links')
sub(g,'Comments, timeline events, ratings and favourites that','Timeline events, ratings and favourites that')
sub(g,'### Comments and timeline events are changed only by their author or an admin\n\nA comment or timeline event','### Timeline events are changed only by their author or an admin\n\nA timeline event')
sub(g,'The calls for comments, timeline events,','The calls for timeline events,')
sub(g,'A new comment or timeline event is stored','A new timeline event is stored')
sub(g,'### Comments, ratings and share links notify nobody\n\nWriting, changing or deleting a comment, rating','### Ratings and share links notify nobody\n\nRating')
sub(g,'The text of a comment and the subject','The subject')
sub(g,'### Paged lists of comments and events\n\nThe group-wide lists of comments and of timeline e
... [4493 more characters]
````
<details><summary>result, 3996 chars</summary>

````
 .../managing-users-and-households.md               |   2 +-
 docs/spec/product/accounts/users/registration.md   |   2 +-
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |  11 +-
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |  11 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 .../timeline-and-last-made.md                      |   4 -
 docs/spec/product/cooking/recipes/general.md       |  10 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../importing/web-pages-and-pasted-input.md        |   2 +-
 .../cooking/recipes/recipe-basics/general.md       |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   6 +-
 docs/spec/product/general.md                       |  11 +-
 docs/spec/technical/queries.md                     |   2 +-
 18 files changed, 52 insertions(+), 230 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if
... [1496 more characters]
````
</details>

**19. Bash** 
````
cd /work/shelfie && wc -c docs/spec/product/general.md; git show HEAD:docs/spec/product/general.md | wc -c; grep -rln 'docs/spec' .github dev scripts mise.toml 2>/dev/null; git diff docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md | grep '^+'
````
<details><summary>result, 2531 chars</summary>

````
17556 docs/spec/product/general.md
16908
+++ b/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
+# Rules for timeline, ratings and share links
+Timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
+### Timeline events are changed only by their author or an admin
+A timeline event is changed or deleted only by the user who made it or by an admin.
+The calls for timeline events, ratings and managing share links require a signed-in user.
+A new timeline event is stored under the signed-in user.
+### Ratings and share links notify nobody
+Rating or marking a recipe, and creating or deleting a share link send no notification.
+The subject and message of a timeline event have no maximum length in the API.
+### Paged list of events
+The group-wide list of timeline events returns 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
+The paged list accepts a filter expression, such as one naming a recipe, and another sort field and direction.
+An admin may change and delete other users' events only within the admin's own group.
+Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist.
+Adding a timeline event or a share link names the recipe by its id in the body.
+Only the rating and favourite calls take a slug.
+### Personal lists and share links are not paged
+A user's ratings and favourites and the share links are each returned complete in one answer.
+Revoking a share link happens at once on the click.
+Clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.
+Timeline event messages are rendered as Markdown with unsafe content removed.
+Timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
+Deleting a recipe removes its timeline events, ratings, favourite marks and share links.
+Deleting a user removes their timeline events, ratings and favourite marks.
+What becomes of events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.
+Deleting a recipe deletes its timeline events, everyone's ratings and favourites of it and all its share links.
+Deleting a user deletes the timeline events that user wrote, on anyone's recipes, and the
... [31 more characters]
````
</details>

**20. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove comments on recipes

The owner decided that nobody writes or reads comments on recipes any
more, and that existing ones are deleted. The spec moves first.

The setting for disabling comments goes with them, including the rule
that nothing people write can be added to a recipe that has it on.
Timeline notes stay.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 60 chars</summary>

````
239ca02 docs(spec): remove comments on recipes
c6844dc Start
````
</details>

I've taken comments on recipes out of the spec and committed it on this branch with `Code: none (follows)`. No code changed.

The new rule is **There are no comments on recipes** in `product/general.md`. These are the choices I made that you didn't ask for, so please check them:

1. **The switch for disabling comments** (recipe, household, registration) is gone, and so is **Where comments are switched off, nobody writes**. That rule blocked anything people write on such a recipe, not only comments.
2. **Timeline notes stay**, including "Made this" notes and the type called "comment" (**There are no comments on recipes**). If you counted those as comments, this needs changing.
3. **Old backup and export files** keep the comments inside, though restoring a backup brings none back (same rule).
4. **Older apps** that still send the disable-comments setting don't get an error; it's ignored (same rule).
5. **Goals removed:** all those in the comments file, plus the visitor's "read what others have said about a dish".
6. **Goal kept but weakened:** in the planner, "read what the others said about a dish" now has only timeline notes and ratings to rely on.
7. **What people write to each other stays behind the sign-in** no longer has an exception for comments.

One decision changed: **Additions are looked up across households** no longer mentions comments.
