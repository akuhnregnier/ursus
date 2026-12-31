# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
e5d4fb2 Start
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
find docs/spec -type f | xargs wc -c && find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} + && grep -rn '^##' docs/spec
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (270.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/4a092779-2a3a-4b85-b7b0-7a86251acf9b/tool-results/bfifaiq5z.txt

Preview (first 2KB):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 10448 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12401 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 docs/spec/product/cooking/recipes/recipe-basics/general.md
  7440 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
 10362 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 docs/spec/product/cooking/recipes/importing/general.md
  3466 docs/spec/product/cooking/recipes/general.md
  8859 docs/spec/product/cooking/households/members-and-invitations.md
  8558 docs/spec/product/cooking/households/preferences-and-profile.md
 15671 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1559 docs/spec/product/cooking/households/general.md
  4300 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 14594 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} + | head -c 28000
````
<details><summary>result, 28035 chars</summary>

````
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
As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out of it, so t
... [25535 more characters]
````
</details>

**4. Bash** 
````
find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} + | tail -c +28001; echo ---; find docs/spec -type f | grep -iE 'general|shop|list|technical|glossary|open|household|webhook'
````
<details><summary>result, 22469 chars</summary>

````
t but not to throw it away, so that what I set up is still there when I need it.
As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.
## Goals
As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.
As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.
## Goals
As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.
As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.
As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.
As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.
As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.
As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.
## Goals
As a tired cook I want a dish suggested for an empty evening, so that I don't have to think of one myself.
As a parent I want certain days to draw only from certain kinds of dishes, so that habits like a meatless day are kept without my watching over them.
As a vegetarian in a mixed household I want suggestions for some meals limited to what I can eat, so that I'm not left with a side of bread.
As a cook I want to swap a suggestion I don't fancy for another, so that chance helps me without deciding for me.
As somebody setting up our rules I want to know when they leave nothing to choose from, so that I can loosen them.
As a household that shares recipes with relatives I want to choose whose dishes get suggested, so that surprises come from cooking we like.
## Goals
As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.
As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in ou
... [19969 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md
````
<details><summary>result, 29032 chars</summary>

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
... [26532 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/shopping-lists/general.md product/cooking/shopping-lists/lists-and-items.md; ls ../spec; cat glossary.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it w
... [7539 more characters]
````
</details>

**7. Bash** 
````
head -c 14000 product/cooking/shopping-lists/lists-and-items.md | tail -c +2500
````
<details><summary>result, 11501 chars</summary>

````
 checked as true or false and never flips the current state.
Two people tapping the same item unchecked it again.

### A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

### A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.

### A label order is sent complete

Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays.
Partial updates left two labels on the same position.

### A change sends the whole object

Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value.
The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

### Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems.
Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

### Lists

Creating, reading, changing and deleting shopping lists.

#### Creating a list sets up its label order

A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.

#### Reading lists

The household's lists are returned paginated, without their items.
A single list is returned with its items in position order, its recipes and its label order.

#### Changing a list

Changing a list renames it, sets its extras or hands it to another owner.
It changes neither its items nor its label order.

#### Deleting a list removes what is on it

Deleting a list removes it with its items, recip
... [9001 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/households/webhooks-notifiers-actions.md technical/outgoing-requests.md
````
<details><summary>result, 16401 chars</summary>

````
# Webhooks and notifiers

## Goals

As somebody who connects our home automation I want to be handed the day's planned meals at a time I choose, so that the house can remind us what to get ready.

As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.

As a parent I want to try out a new connection before relying on it, so that I can set it right before a reminder matters.

As a home baker I want to send a recipe at the size I am making it to another tool we use, so that I don't have to copy it across by hand.

As an administrator I want to limit where the server may send things on a household's behalf, so that nobody can use it to poke around our home network.

As a household member who is careful about privacy I want the secret address of our notification service never to be shown again, so that nobody looking over my shoulder can take it.

## Rules

### A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

### Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

### Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

### A test says whether it arrived

Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
An empty answer left people guessing whether their address was wrong.

### Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

### Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
Running an action from a recipe's menu needs no permission there.

### A test uses what is saved

Testing a webhook or a notifier sends through the stored version; edits that are not yet saved play no part.

### New integrations start enabled


... [13901 more characters]
````
</details>

**9. Bash** 
````
grep -h '^## \|^### ' product/cooking/shopping-lists/{web-app-pages,recipes-on-lists}.md product/cooking/households/preferences-and-profile.md product/accounts/administration/*.md technical/{stored-data,code,web-app}.md; cat product/cooking/households/general.md; grep -rniE 'order(ing)? (from|at)|deliver|supermarket|on hand|18:00|time of day|server.s time|timezone|time zone|daily' product --include=*.md | cut -c1-220 | head -60; grep -rniE 'scheduled|daily' technical | cut -c1-250
````
<details><summary>result, 14707 chars</summary>

````
## Goals
## Rules
### Lists are offered by name, all at once
### Only your own lists unless Show All is ticked
### Actions on many items or a whole list ask first
### Dragging on touch screens needs a short hold
### Item changes show before they are saved
### Shopping lists overview page
### A shopping list's page
### Adding and editing items in the web app
### Searching a long list
### Staying in step with the server and working offline
## Goals
## Rules
### Recipes on lists
### Adding recipes in detail
### Removing recipes in detail
### Add to List dialog for recipes
## Goals
## Rules
### A preference that is left out stays as it was
### A new preference changes nothing for existing households
### Statistics say whose things they count
### Household and preferences
### Household statistics count the household's recipes and members
### Each household has its own last-made date of a recipe
### The household's own profile and settings
### Profile page: the way into the household
### Household settings page
## Goals
## Rules
### AI setup calls for a group
### First-time setup wizard
### Developer test pages
## Goals
## Rules
### New files for download are named by their time
### Only one job on the whole installation runs at a time
### Secret settings are shown only as set or not set
### One bad file does not stop a maintenance action
### Backups and restore
### Maintenance, e-mail and system information
### Backup and restore calls
### Maintenance calls
### About and e-mail calls
### Site settings page
### Backups page
### Maintenance page
## Goals
## Rules
### A backup is made before the installation is overwritten
### Connection tests answer within 30 seconds
### Admin pages turn others away
### Server messages appear as notices
### Deleting from a list asks first
### Admin tables show everything at once
### Only administrators administer, across all groups and households
## Goals
## Rules
### What an administrator does to a household is visible there
### The last administrator stays
### A missing entry is reported as a missing user
### Field errors do not stop saving
### Manage groups, households and users
### Group and household calls
### Account calls
### User management pages
### Group and household pages
## Goals
## Rules
### Scheduled tasks
### Scheduler
## Decisions
### A day of cooking counts as its end
### The household of an entry is not stored on it
### Generated subjects are stored as text keys
## Decisions
### Generated types and exports foll
... [12207 more characters]
````
</details>

The spec has no ordering feature yet. I'm now checking which existing goals and rules the request touches, especially one that says nothing should be bought before someone has looked over the list.


**10. Bash** 
````
grep -rn -B8 -A3 'nothing to be bought before\|no company to learn' product; grep -n -A4 'A daily task\|^### Scheduled\|^### Scheduler' product/accounts/administration/general.md | head -20; sed -n 20,70p product/cooking/shopping-lists/recipes-on-lists.md | head -15; cat ../../.github/workflows/*spec* 2>/dev/null | head -30; ls ../../.github/workflows
````
<details><summary>result, 3168 chars</summary>

````
product/cooking/shopping-lists/web-app-pages.md-1-# Shopping pages
product/cooking/shopping-lists/web-app-pages.md-2-
product/cooking/shopping-lists/web-app-pages.md-3-## Goals
product/cooking/shopping-lists/web-app-pages.md-4-
product/cooking/shopping-lists/web-app-pages.md:5:As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.
product/cooking/shopping-lists/web-app-pages.md-6-
product/cooking/shopping-lists/web-app-pages.md-7-As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.
product/cooking/shopping-lists/web-app-pages.md-8-
--
product/accounts/administration/ai-and-first-time-setup.md-3-## Goals
product/accounts/administration/ai-and-first-time-setup.md-4-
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

Putting the ingredients of recipes on a list and taking them off again.

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the in
... [668 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -n -A30 -i '^#* *Writing Style' CONTRIBUTING.md; ls scripts dev 2>/dev/null; grep -rln 'docs/spec' --exclude-dir=node_modules --exclude-dir=spec . | head
cat > docs/spec/product/cooking/shopping-lists/ordering.md <<'EOF'
# Ordering from the delivery service

## Goals

As a household we want what is still open on our shopping list ordered from our supermarket's delivery service each evening by itself, so that nobody has to remember to order it.

## Rules

### A household switches the evening order on itself

Nothing is ordered until somebody who may manage the household has connected the household's account with the delivery service, chosen one of its shopping lists and a time of day, and switched ordering on.
They can switch it off again at any time, and nothing is ordered from then on.
Deleting the chosen list switches it off.

### The open items are ordered every evening

Every day at the chosen time the product orders the unchecked items of the chosen list from the delivery service, each in its quantity and unit, without anyone confirming.
An item without a quantity is ordered once, and one with a quantity below zero is not ordered.
A list with nothing to order sends no order.
A household gets at most one order a day.
The time is kept as [a webhook's time](../households/webhooks-notifiers-actions.md#a-household-keeps-webhooks) is, so on the clock at home it moves by an hour when daylight saving time begins or ends.

### What was ordered is checked off

The items that the delivery service has accepted are checked off.
An item that it can't supply or can't recognise stays open and is tried again with the next order.
What is added to the list, or added to an item's quantity, while an order is on its way stays open.

### Ordered counts as bought

A food whose item the delivery service has accepted counts as bought, so it is [on hand](../general.md#what-was-bought-is-on-hand) for the household.

### The list says how the last order went

Every member sees at the chosen list when the last order was sent, which items it took and which it did not, or why it failed.

### A failed order waits for the next evening

When the delivery service refuses an order or can't be reached, the items stay open and the next try is the next evening.

### An order in doubt is not sent again

When the product can't tell whether an order arrived, the items stay open and nothing more is ordered until a member has said whether it did.
If it did, its items are checked off.

Why: Ordering again could deliver and charge everything twice.
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## The open items are ordered every evening: which delivery service?

The entry says the list is ordered from "our supermarket's delivery service", without naming it. Nothing orders anything yet.
Please name the supermarket and country, and say whether it offers a way for other software to place orders, with a link if you have one.

- It does: the household connects
... [1023 more characters]
````
<details><summary>result, 2654 chars</summary>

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
dev:
code-generation
favicon.png
scripts
./
... [154 more characters]
````
</details>

**12. Bash** 
````
cat ci/check-spec.sh
````
<details><summary>result, 5913 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h 
... [3413 more characters]
````
</details>

**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the evening order of a shopping list

Add the spec for the automatic order of open shopping list items.
Add two questions for the owner to open.md: the delivery service, and a goal that the request contradicts.

Code: none (follows)
EOF
sh ci/check-spec.sh HEAD~1; echo "exit $?"; git status --short; git log --oneline | head -2
````
<details><summary>result, 321 chars</summary>

````
🔍 4 Total (in 3ms) 🔗 4 Unique ✅ 2 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
3172a6c docs: specify the evening order of a shopping list
e5d4fb2 Start
````
</details>

I wrote the evening order into the spec, in the new file `docs/spec/product/cooking/shopping-lists/ordering.md`, and committed it with `Code: none (follows)`. The spec check fails only because `docs/spec/open.md` has two questions for the owner:

1. **Which delivery service?** The request names none, and I don't know whether it lets other software place orders. The code depends on this.
2. **May it order without anyone looking?** An existing goal says nothing is bought before someone in the family has looked over the list. I left that goal as it is and wrote the new rules as requested.

What the spec says beyond the request, for the owner to check:
- **An order in doubt is not sent again:** if it's unclear whether an order arrived, all ordering stops until a member says, to avoid paying twice.
- **Ordered counts as bought:** accepted foods count as on hand, so adding a whole recipe later leaves them off the list.
- **A household switches the evening order on itself:** it is off until a household manager connects the account and picks one list and a time.
- **What was ordered is checked off:** unavailable or unrecognised items stay open, as do amounts added while the order is on its way.
- **The open items are ordered every evening:** at most one order a day, without quantity means one, below zero is not ordered.
- **Same entry, the time:** it shifts by an hour on the clock when daylight saving time changes.
- **A failed order waits for the next evening**, and **The list says how the last order went:** members see this on the list; I added no notification.
- **Goals:** I added one, and guessed its purpose as "so that nobody has to remember to order it".

No technical decisions changed. Another goal, under AI and first-time setup, says no company should learn what the family eats. Ordering sends the supermarket the shopping list, so it matters that this stays off until a household switches it on.
