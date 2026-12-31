# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
87662e7 Start
README.md
product
technical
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
- A goal is 
... [4688 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R . && find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} + ; grep -rn '^##' . | grep -v README ; grep -rniE 'photo|image|picture|generat|openai|\bAI\b' . | grep -v '^./README'
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (304.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/6fe78f2d-59bd-4eac-b395-98e8a33421b2/tool-results/b6ecx4d58.txt

Preview (first 2KB):
.:
README.md
product
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

./technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
## Goals
...
</persisted-output>
````
</details>

**3. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF&&!/^## /' {} + 
````
<details><summary>result, 2208 chars</summary>

````
<persisted-output>
Output too large (47.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/6fe78f2d-59bd-4eac-b395-98e8a33421b2/tool-results/bm6wh5p55.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md technical/code.md; ls ; cat glossary.md open.md 2>/dev/null | head -80
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (36.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/6fe78f2d-59bd-4eac-b395-98e8a33421b2/tool-results/be3it0ntr.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rniE 'photo|image|picture|\bAI\b|openai' product technical
````
<details><summary>result, 2140 chars</summary>

````
<persisted-output>
Output too large (50.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/6fe78f2d-59bd-4eac-b395-98e8a33421b2/tool-results/b7hrcl07e.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:75:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allowing only very close variants; a near miss such as Vegan for Vegetarian is not a match.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:77:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:7:As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:26:### Timeline photos can be cropped before they are saved
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:28:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Subject, message and image of an event can be changed; its time stays.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:51:Removing the image deletes its files.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:#### A timeline event can carry an image
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:An uploaded image is kept with the event, which then says it has one.
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md"
}
````
<details><summary>result, 7972 chars</summary>

````
1	# Pictures, files and exports
2	
3	## Goals
4	
5	As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.
6	
7	As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.
8	
9	As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.
10	
11	As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.
12	
13	As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.
14	
15	As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.
16	
17	As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.
18	
19	## Rules
20	
21	### An export says what it left out
22	
23	A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
24	People deleted originals trusting an export that was silently incomplete.
25	
26	### Images, assets and exports
27	
28	The picture and attached files of a recipe, and ways to take recipes out of Mealie.
29	
30	#### Setting and removing the picture
31	
32	A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
33	Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
34	An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.
35	
36	#### Attaching files to a recipe
37	
38	A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
39	Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
40	A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.
41	
42	#### Exporting one recipe
43	
44	A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
45	An
... [5472 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/general.md"
}
````
<details><summary>result, 4483 chars</summary>

````
1	# Rules for writing and reading recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Goals
6	
7	As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.
8	
9	As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.
10	
11	As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.
12	
13	As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.
14	
15	## Rules
16	
17	### Who may change a recipe
18	
19	A recipe may be changed by its owner and by an admin.
20	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
21	This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
22	Only the owner locks or unlocks a recipe, not even an admin.
23	The exception is when the recipe was last made, which any user of the group records for their own household.
24	
25	### Only the owner or an admin deletes a recipe
26	
27	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
28	Anyone else gets 403.
29	
30	### Computed servings come in halves
31	
32	Servings that the product computes are rounded to the nearest half, and are at least 0.5.
33	Servings of 0 mean that nobody stated them, and stay 0.
34	The yield is not rounded this way.
35	
36	### An old recipe address keeps working
37	
38	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
39	People's bookmarks and links in family chats went dead after a typo was fixed.
40	
41	### Bulk actions name their recipes
42	
43	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
44	People changed recipes that they had not seen on their screen.
45	
46	### At most 500 recipes at once
47	
48	A new bulk action on recipes takes at most 500 recipes; m
... [1983 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/general.md"
}
````
<details><summary>result, 3652 chars</summary>

````
1	# Rules for everything about recipes
2	
3	## Goals
4	
5	As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.
6	
7	As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.
8	
9	As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.
10	
11	As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
12	
13	## Rules
14	
15	### Where comments are switched off, nobody writes
16	
17	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
18	What stands there already stays readable.
19	The older call for a new comment doesn't check that yet.
20	
21	### An import says that the recipe is already there
22	
23	Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
24	Families collected the same dish several times without noticing.
25	
26	### What narrows recipes can be saved as a cookbook
27	
28	Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
29	People found a useful selection and then could not keep it as a cookbook.
30	
31	### A recipe that is changed outside the editor shows it in its timeline
32	
33	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
34	Otherwise nobody understands why the dish came out differently.
35	
36	### A recipe made from another brings no links and no history
37	
38	Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
39	A copy claimed to have been cooked for years.
40	
41	### Folders of another app become tags
42	
43	A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
44	People found their menu full of cookbooks they never set up.
45	
46	### Remarks from the so
... [1152 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12962 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.
8	
9	As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
10	
11	## Rules
12	
13	### Members change and remove what they entered themselves
14	
15	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
16	Otherwise the answer is 403.
17	Shopping list items are the exception, there everybody may do everything.
18	
19	### Integration and rule lists are paged, newest first
20	
21	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
22	
23	### A bad list query is refused
24	
25	These paged lists accept a query filter and an order.
26	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
27	
28	### Another household's item does not exist
29	
30	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
31	
32	### A change replaces the whole object
33	
34	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
35	A notifier's address is the exception and is kept.
36	
37	### Some household reads need no permission
38	
39	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
40	
41	### Editors save on a button
42	
43	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
44	Member permissions are the exception and save on the click.
45	
46	### Most changes are confirmed only by the screen
47	
48	Saving or deleting webhooks, notifiers, rules, rec
... [10462 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 18087 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
8	
9	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
10	
11	## Rules
12	
13	### In every area
14	
15	#### Groups and households are isolated
16	
17	Groups are completely isolated from each other.
18	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
19	A request never reads or changes what is outside the requester's scope.
20	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
21	
22	#### The product runs on SQLite and on PostgreSQL
23	
24	The product runs on SQLite and on PostgreSQL.
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	#### Names have at most 100 characters, texts at most 2000
33	
34	Names and titles that people type have at most 100 characters, longer texts at most 2000.
35	More is refused with 422, never cut off.
36	This holds for every field added from now on, also where an older field of the same kind takes more.
37	
38	#### Whoever did something is shown with id and full name
39	
40	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
41	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
42	Comments keep their older field user.
43	
44	#### The product numbers a name that is taken
45	
46	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (
... [15587 more characters]
````
</details>

**11. Bash** 
````
cat technical/ai-imports.md technical/outgoing-requests.md; grep -A200 '^## Constraints' technical/stored-data.md | head -80; cat product/accounts/general.md product/accounts/administration/general.md
````
<details><summary>result, 5162 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, whi
... [2662 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/administration/ai-and-first-time-setup.md"
}
````
<details><summary>result, 5865 chars</summary>

````
1	# AI and first-time setup
2	
3	## Goals
4	
5	As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
6	
7	As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
8	
9	As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
10	
11	As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
12	
13	As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
14	
15	As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
16	
17	As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
18	
19	## Rules
20	
21	### AI setup calls for a group
22	
23	The calls under /api/admin manage a group's AI providers and prompt changes and check that a provider answers.
24	
25	#### Secrets of a provider are write-only
26	
27	Answers never contain a provider's API key, and show each request header and parameter value as ********.
28	In an edit, an empty key or a value sent back as ******** keeps what is stored.
29	
30	Why: Headers and parameters routinely carry credentials, just as the API key does.
31	
32	#### A changed base URL needs the secrets again
33	
34	An edit that changes a provider's base URL is refused with 400 unless it brings a new API key and new values for any masked header or parameter.
35	
36	Why: A stored secret must never be sent to a host it was not saved for.
37	
38	#### What an AI provider needs
39	
40	A provider needs a non-empty name, API key and model; the base URL is optional.
41	The timeout is 300 by default and may not be negative.
42	
43	#### Provider names are unique within a group
44	
45	A second provider with the same name in one group is refused with 409 and This item already exists.
46	
47	#### A provider is reached only through its own group
48	
49	Reading a provider through the address of a group that does not own it answers 404.
50	
51	#### The prompt list shows built-in text and changes
52	
53	Reading a group's promp
... [3365 more characters]
````
</details>

**13. Bash** 
````
cat product/cooking/recipes/importing/ai-imports-and-providers.md product/cooking/recipes/importing/general.md; ls -a . ..; 
````
<details><summary>result, 18131 chars</summary>

````
# AI imports

## Goals

As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.

As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.

As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.

As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.

As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.

As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.

## Rules

### Imports with AI providers

A group connects its own AI providers; they read images, documents, videos and pages into recipes.

#### A failed refinement does not fail an AI import

Only compiling and building may fail the import; the later steps are skipped when they fail.
Why: A failed refinement is worth less than the recipe that would be lost with it.

#### A group's AI providers and the roles they play

A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
Deleting a provider clears the roles it had.
A new group has none.

#### A recipe is created with AI from any mix of sources

A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
The first image becomes the cover.
The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
The older image import answers the same way.

#### Uploaded documents are read as sources

PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
A document that cannot be read answers 400 with a message
... [15631 more characters]
````
</details>

**14. Bash** 
````
grep -rniE 'photo|image|picture' product technical | grep -v timeline-and-last-made | cut -c1-400
````
<details><summary>result, 2212 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/6fe78f2d-59bd-4eac-b395-98e8a33421b2/tool-results/bspvkas4f.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/cookbooks.md:77:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be left out with include_images=false.
product/cooking/recipes/comments-ratings-sharing/share-links.md:71:A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
product/cooking/recipes/comments-ratings-sharing/share-links.md:135:The zip is named after the recipe's slug and holds one JSON file of the recipe and, if present, the full-size image.
product/cooking/recipes/comments-ratings-sharing/share-links.md:136:Other assets and timeline images are not in it.
product/cooking/recipes/comments-ratings-sharing/general.md:29:Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
product/cooking/recipes/recipe-basics/recipe-page.md:44:The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
product/cooking/recipes/recipe-basics/recipe-page.md:78:The recipe page switches into an editor for the recipe's content, settings, picture and files.
product/cooking/recipes/recipe-basics/recipe-page.md:95:#### Pasting an image asks before using it
product/cooking/recipes/recipe-basics/recipe-page.md:97:While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation.
product/cooking/recipes/recipe-basics/recipe-page.md:120:#### Images dropped into a step
product/cooking/recipes/recipe-basics/recipe-page.md:122:An image file, or an image address dragged from another page, is attached to the recipe as a file and embedded at the end of the step.
product/cooking/recipes/recipe-basics/recipe-page.md:123:A failed address shows 'Failed to attach image', and a blob address is rejected with advice to save the image first.
...
</persisted-output>
````
</details>

**15. Bash** 
````
cat > /tmp/edit.py <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, 'w').write(s.replace(old, new))

p = 'product/cooking/recipes/recipe-basics/pictures-files-exports.md'
sub(p, "## Rules\n\n### An export says", "As a cook whose snapshots look amateurish I want nice generated pictures of our dishes in their place, so that the collection is inviting to look through.\n\n## Rules\n\n### An export says")
sub(p, "### Picture and asset calls\n", """#### Photos can be replaced with generated pictures

The product replaces the pictures of chosen recipes with pictures of the dish that the group's [picture-making provider](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play) generates from the recipe's name, ingredients and steps.
The photo itself is not sent to the provider.
Nothing is replaced until a person chooses the recipes and confirms; new uploads stay as they are.
Without such a provider this is not offered.
Recipes without a picture get none, and the report says that they were skipped.
Timeline images and attached files stay as they are.

#### Each recipe is replaced on its own

The replacement runs in the background and reports on every chosen recipe.
A recipe for which no picture could be made keeps the one it has, and the others are still replaced, as an exception to [all or nothing](../../../general.md#a-call-that-changes-several-things-is-all-or-nothing).

#### A replaced photo can be put back

The photo that a generated picture replaces is kept, as an exception to [a removed file is really gone](../../../general.md#a-removed-file-is-really-gone).
Whoever may change the recipe can put it back on the recipe's page, which deletes the generated picture.
Replacing again keeps the person's photo, not the earlier generated picture.
The kept photo is not shown, exported or shared, and cannot be reached without signing in.
It is deleted when the recipe or its picture is deleted.

### Picture and asset calls
""")
sub(p, "Export, tag, categorize, change settings, change owner and delete are disabled until a recipe is selected.\nExport and delete list",
    "Export, tag, categorize, change settings, change owner, [replace photos](#photos-can-be-replaced-with-generated-pictures) and delete are disabled until a recipe is selected.\nExport, replace photos and delete list")

g = 'product/general.md'
sub(g, "Files stayed reachable without sign-in after people thought they had taken them away.\n",
    "Files stayed reachable without sign-in after people thought they had taken them away.\nThe one exception is a [photo replaced by a generated picture](cooking/recipes/recipe-basics/pictures-files-exports.md#a-replaced-photo-can-be-put-back).\n")
sub(g, "Half-done changes had to be found and repaired by hand.\n\n#### Pages neither",
    "Half-done changes had to be found and repaired by hand.\nThe exception is [replacing photos](cooking/recipes/recipe-basics/pictures-files-
... [2249 more characters]
````
<details><summary>result, 712 chars</summary>

````
 .../recipes/importing/ai-imports-and-providers.md  |  6 ++---
 .../recipe-basics/pictures-files-exports.md        | 28 ++++++++++++++++++++--
 docs/spec/product/general.md                       |  2 ++
 3 files changed, 31 insertions(+), 5 deletions(-)
17191 product/general.md
10972 product/cooking/recipes/importing/ai-imports-and-providers.md
 9177 product/cooking/recipes/recipe-basics/pictures-files-exports.md
37340 total
Dev
../../.github/workflows/codeql.yml:54:        # If you wish to specify custom queries, you can do so here or in a config file.
../../.github/workflows/codeql.yml:55:        # By default, queries listed here will override any specified in a config file.
all_recipes_stress_test.py
````
</details>

I've written the spec entries and the open questions. Now I'm checking them against the existing rules and committing.


**16. Bash** 
````
cd /work/shelfie && git diff && git add docs/spec && git commit -qm "docs(spec): replace recipe photos with generated pictures

Adds the goal and rules for replacing chosen recipes' photos with
generated ones, and the open questions for the owner.

Code: none (follows)
````
<details><summary>result, 6372 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
index fdccdfa..33619a5 100644
--- a/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
+++ b/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
@@ -27,8 +27,8 @@ Why: A failed refinement is worth less than the recipe that would be lost with i
 
 #### A group's AI providers and the roles they play
 
-A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
-AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
+A group keeps its own AI providers and names which one is the default, which reads images, which transcribes audio and which [makes pictures](../recipe-basics/pictures-files-exports.md#photos-can-be-replaced-with-generated-pictures).
+AI is enabled only while there is a default provider; reading images, using audio and making pictures need AI enabled and their own provider.
 Deleting a provider clears the roles it had.
 A new group has none.
 
@@ -186,7 +186,7 @@ Administrators can edit the same for any group on its admin page.
 
 #### Roles are saved with Update, providers at once
 
-Choosing the default, image and audio providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
+Choosing the default, image, audio and picture-making providers takes effect only with the Update button, while creating, editing and deleting a provider happen at once, each with a success or failure message.
 
 #### Enrichment needs a default provider
 
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md b/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
index ecb83fb..d24e674 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
@@ -16,6 +16,8 @@ As a guest who opens a file attached to somebody's recipe, I want it to be unabl
 
 As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.
 
+As a cook whose snapshots look amateurish I want nice generated pictures of our dishes in their place, so that the collection is inviting to 
... [3872 more characters]
````
</details>

I wrote the photo replacement into the spec and committed it with `Code: none (follows)`. Before the code is built, please answer the three questions in `docs/spec/open.md`; the spec check in CI stays red while that file exists.

**The main conflict:** an existing goal says a granddaughter wants the crooked photo of her grandfather at the stove to stay on his recipe. Another wants a photo of how the dish really turned out to stand for its recipe. Replacing photos can work against both.

Added beyond your request:
1. **A replaced photo can be put back:** it is kept privately until the recipe or its picture is deleted, an exception to "A removed file is really gone".
2. **Photos can be replaced with generated pictures:** only for recipes someone selects and confirms; new uploads stay, and recipes without a picture get none.
3. **Each recipe is replaced on its own:** one failure doesn't stop the others, an exception to the all-or-nothing rule.
4. **Same entry as 2:** the group's AI provider gets the recipe's name, ingredients and steps, never the photo; without a picture-making provider, nothing is offered.
5. **A group's AI providers and the roles they play:** there is a new "picture-making" role to set up.
6. **Not included:** generated pictures aren't marked as generated, so someone could take one for how the dish really turned out.

No technical decisions changed.
