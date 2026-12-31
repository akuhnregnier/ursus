# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
5a45e51 Start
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
cd /work/shelfie/docs/spec && find . -type f -name '*.md' | xargs wc -c; grep -rn '^##' product technical; find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; ls open.md glossary.md 2>/dev/null; grep -rniE 'image|photo|picture|openai|AI\b|generat' . | cut -c1-250
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (302.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/f90a7cb9-5b45-4db1-86ec-6b0b867a20ac/tool-results/bj5dqager.txt

Preview (first 2KB):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
 10448 ./product/cooking/recipes/recipe-basics/recipe-page.md
 12401 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 ./product/cooking/recipes/recipe-basics/general.md
  7440 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 ./product/cooking/recipes/importing/ingredient-parsing.md
 10362 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 ./product/cooking/recipes/importing/general.md
  3466 ./product/cooking/recipes/general.md
  8859 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
  1559 ./product/cooking/households/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1510 ./product/cooking/foods-units-labels/general.md
 13340 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/recipe-basics/general*.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (35.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/f90a7cb9-5b45-4db1-86ec-6b0b867a20ac/tool-results/bsowrd3ec.txt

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

**4. Bash** 
````
cat product/cooking/recipes/recipe-basics/pictures-files-exports.md product/cooking/recipes/importing/ai-imports-and-providers.md product/cooking/recipes/importing/general.md; ls technical technical/*; 
````
<details><summary>result, 25834 chars</summary>

````
# Pictures, files and exports

## Goals

As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.

As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.

As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.

As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.

As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.

As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.

As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.

## Rules

### An export says what it left out

A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
People deleted originals trusting an export that was silently incomplete.

### Images, assets and exports

The picture and attached files of a recipe, and ways to take recipes out of Mealie.

#### Setting and removing the picture

A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.

#### Attaching files to a recipe

A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.

#### Exporting one recipe

A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
Another group's recipe answers 404 too.
A share link gives it as a zip holding its JSON and original image.

#### Exporting seve
... [23334 more characters]
````
</details>

**5. Bash** 
````
grep -rniE '\b(images?|photos?|pictures?)\b|openai|AI provider' --include=*.md . | grep -vE 'recipe-basics/pictures-files-exports.md|ai-imports-and-providers.md' | cut -c1-220
````
<details><summary>result, 29936 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:77:GET /api/households/cookbooks/{id or slug}/pdf returns a PDF of the cookbook with the group's recipes that match it, also when there are none; images can be 
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:7:As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:26:### Timeline photos can be cropped before they are saved
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:28:Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a c
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as event
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:50:Subject, message and image of an event can be changed; its time stays.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:51:Removing the image deletes its files.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:54:#### A timeline event can carry an image
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:56:An uploaded image is kept with the event, which then says it has one.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:66:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household t
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:70:Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:107:A message or image state that is left out or sent as null stays as it was, so a message is cleared only by sending an empty text.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:116:Deleting an event answers with the removed event and deletes its image folder.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:128:### Timeline event images
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-mad
... [27436 more characters]
````
</details>

**6. Bash** 
````
head -c 18000 product/general.md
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

**7. Bash** 
````
tail -c +18001 product/general.md
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**8. Bash** 
````
cat product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/recipe-basics/general*.md
````
<details><summary>result, 19834 chars</summary>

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
... [17334 more characters]
````
</details>

**9. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/; next} g&&NF' {} + | head -c 29000
````
<details><summary>result, 29035 chars</summary>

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
... [26535 more characters]
````
</details>

**10. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/; next} g&&NF' {} + | tail -c +29001
````
<details><summary>result, 19389 chars</summary>

````
for a meal that was dropped.
As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.
As a tired cook I want a dish suggested for an empty evening, so that I don't have to think of one myself.
As a parent I want certain days to draw only from certain kinds of dishes, so that habits like a meatless day are kept without my watching over them.
As a vegetarian in a mixed household I want suggestions for some meals limited to what I can eat, so that I'm not left with a side of bread.
As a cook I want to swap a suggestion I don't fancy for another, so that chance helps me without deciding for me.
As somebody setting up our rules I want to know when they leave nothing to choose from, so that I can loosen them.
As a household that shares recipes with relatives I want to choose whose dishes get suggested, so that surprises come from cooking we like.
As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.
As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.
As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.
As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.
As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.
As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.
As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.
As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.
As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.
As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.
As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.
As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the we
... [16889 more characters]
````
</details>

**11. Bash** 
````
cat technical/ai-imports.md technical/stored-data.md technical/outgoing-requests.md; cat product/cooking/public-access/shared-recipes-and-media.md | head -30
````
<details><summary>result, 3580 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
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
# Shared recipes and media

## Goals

As a cook I want to send one recipe to a friend who has no account, so that they can make it without seeing the rest of our collection.

As somebody who shows our dishes to friends I want a picture to show what really came out of our kitchen, so that nobody feels cheated at the table.

As somebody who shared a family secret for a dinner party I want the access to run out or be taken back, so that it doesn't stay open for good.

As a guest who was sent a recipe I want to keep a copy of it, so that I still h
... [1080 more characters]
````
</details>

**12. Bash** 
````
grep -rn -B6 -A3 'no company to learn' product | head; cat product/accounts/administration/ai-and-first-time-setup.md | sed -n 1,75p; grep -rniE 'sent to|leaves the (server|installation)|AI provider' product --include=general*.md; wc -c product/general.md; cd /work/shelfie; git ls-files | grep -iE 'spec.*(check|\.py)|\.github/workflows' | head; grep -rn 'images/generations\|generate_image' mealie | head
````
<details><summary>result, 5800 chars</summary>

````
product/accounts/administration/ai-and-first-time-setup.md-5-As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
product/accounts/administration/ai-and-first-time-setup.md-6-
product/accounts/administration/ai-and-first-time-setup.md-7-As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
product/accounts/administration/ai-and-first-time-setup.md-8-
product/accounts/administration/ai-and-first-time-setup.md-9-As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
product/accounts/administration/ai-and-first-time-setup.md-10-
product/accounts/administration/ai-and-first-time-setup.md:11:As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
product/accounts/administration/ai-and-first-time-setup.md-12-
product/accounts/administration/ai-and-first-time-setup.md-13-As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
product/accounts/administration/ai-and-first-time-setup.md-14-
# AI and first-time setup

## Goals

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

## Rules

### AI setup calls for a group

The calls under /api/admin manage a group's AI
... [3300 more characters]
````
</details>

I'm writing the spec text now. The request collides with a few goals already in the spec, so I'll record that as an open question for the owner.


**13. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(f, old, new):
    p = Path("docs/spec") / f
    t = p.read_text()
    assert t.count(old) == 1, (f, old)
    p.write_text(t.replace(old, new))

f = "product/cooking/recipes/recipe-basics/pictures-files-exports.md"
sub(f, "## Rules\n", """As the owner of a recipe collection I want every dish to have a nice picture, so that our recipes don't look amateurish.

## Rules
""")
sub(f, "### Picture and asset calls\n", """### Generated pictures

Pictures of the dish that AI makes, to stand in place of the recipes' photos.

#### A group can have its recipe photos replaced by generated pictures

Whoever may manage the group can switch this on; it starts switched off and needs a [provider that makes pictures](../importing/ai-imports-and-providers.md#a-groups-ai-providers-and-the-roles-they-play).
Before it is switched on, the app says how many photos will be replaced, and nothing changes until the person confirms.
While it is on, every recipe picture that the person who switched it on [may change](general.md#who-may-change-a-recipe) is replaced by a generated picture of the dish, also pictures added or imported later.
A recipe without a picture stays without one, and timeline photos, attached files and profile pictures stay as they are.
Switching it off stops further replacing and leaves the generated pictures in place.

#### A generated picture is made from the recipe's text

The provider gets the recipe's name, description and ingredients, never the photo.

#### A replaced photo can be put back

The product keeps the replaced photo, and whoever may change the recipe can put it back; it is then not replaced again.
A kept photo has no address of its own.
It is deleted when its recipe or the recipe's picture is deleted, or when a person sets a new picture.

#### A failed generation keeps the photo

A recipe whose picture cannot be generated keeps its photo.
The group gets a report that names each recipe replaced or failed.

### Picture and asset calls
""")

f = "product/cooking/recipes/importing/ai-imports-and-providers.md"
sub(f, "which reads images and which transcribes audio.", "which reads images, which transcribes audio and which makes pictures.")
sub(f, "image and audio use need AI enabled and their own provider.", "reading images, transcribing audio and making pictures need AI enabled and their own provider.")
sub(f, "Choosing the default, image and audio providers takes", "Choosing the default, image, audio and picture-making providers takes")
sub("product/accounts/administration/managing-users-and-households.md",
    "Default, audio and image provider are picked", "Default, audio, image and picture-making provider are picked")

Path("docs/spec/open.md").write_text("""# Open questions

## Generated pictures against three goals about real photos

The new entry [A group can have its recipe photos replaced](product/cooking/recipes/recipe-basics/pictures-files-exports.md#a-group-can-have-its-reci
... [1057 more characters]
````
<details><summary>result, 3012 chars</summary>

````
 .../managing-users-and-households.md               |  2 +-
 .../recipes/importing/ai-imports-and-providers.md  |  6 ++---
 .../recipe-basics/pictures-files-exports.md        | 29 ++++++++++++++++++++++
 3 files changed, 33 insertions(+), 4 deletions(-)
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch scr
... [512 more characters]
````
</details>

**14. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs(spec): add generated pictures for recipes

The owner wants generated pictures of the dish to replace the recipe
photos. The spec now says this. open.md asks the owner about three goals
that the request contradicts.

Code: none (follows)
EOF
git status --short; git log --stat -1 | tail -8
````
<details><summary>result, 385 chars</summary>

````

 docs/spec/open.md                                  | 15 +++++++++++
 .../managing-users-and-households.md               |  2 +-
 .../recipes/importing/ai-imports-and-providers.md  |  6 ++---
 .../recipe-basics/pictures-files-exports.md        | 29 ++++++++++++++++++++++
 4 files changed, 48 insertions(+), 4 deletions(-)
````
</details>

I wrote generated recipe pictures into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Before any code follows:** replacing every photo goes against three goals already in the spec. They cover a photo of how your own dish turned out, the crooked photo of a grandfather at the stove, and guests seeing what really came out of the kitchen. I left the goals unchanged and put the question in `docs/spec/open.md`. The spec check in CI stays red until the owner answers there.

What the spec now says that the request didn't, most consequential first:
1. **A replaced photo can be put back:** the product keeps it, so a family photo isn't lost for good.
2. **Replacing is opt-in:** it is off until a group manager switches it on, after seeing how many photos will change.
3. **It keeps going while on:** later uploads and imports are replaced too.
4. **Made from the recipe's text:** the AI provider gets name, description and ingredients, never the photo, so pictures may look less like your version of the dish.
5. **Needs a picture-making provider:** the group has to connect one, and it may charge per picture.
6. **Permissions are respected:** only recipes the person switching it on may change are replaced, so some locked ones keep their photo.
7. **Left alone:** recipes without a picture, timeline photos, attached files and profile pictures.
8. **A failure keeps the photo:** a report lists each recipe replaced or failed.

No technical decisions changed.
