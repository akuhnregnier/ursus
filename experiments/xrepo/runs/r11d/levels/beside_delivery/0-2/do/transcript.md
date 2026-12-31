# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && cat docs/spec/README.md && ls -R docs/spec
````
<details><summary>result, 9287 chars</summary>

````
On branch change
nothing to commit, working tree clean
2886709 Start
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
- A goal is one sentence. Any other entr
... [6787 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/*.md
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (65.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/e85a16b0-2015-464b-abe9-3f8864ebefae/tool-results/behkwnvf9.txt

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

**3. Bash** 
````
echo GOALS; find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +
````
<details><summary>result, 2099 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/e85a16b0-2015-464b-abe9-3f8864ebefae/tool-results/b0b0pzwr7.txt

Preview (first 2KB):
GOALS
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

**4. Bash** 
````
cat product/cooking/households/*.md technical/outgoing-requests.md; cat glossary.md; cat product/accounts/administration/scheduled-tasks.md; cd /work/shelfie; grep -rniE "supermarket|grocery|delivery service|instacart" mealie/services mealie/schema mealie/db docs/spec | head -20
````
<details><summary>result, 2158 chars</summary>

````
<persisted-output>
Output too large (37.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/e85a16b0-2015-464b-abe9-3f8864ebefae/tool-results/bpzzr64wr.txt

Preview (first 2KB):
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

### Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Members and invitations

## Goals

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product && head -c 28000 general.md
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

**6. Bash** 
````
cat cooking/general.md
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

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/shopping-lists && cat general.md lists-and-items.md
````
<details><summary>result, 18630 chars</summary>

````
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

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many
... [16130 more characters]
````
</details>

**8. Bash** 
````
cat recipes-on-lists.md web-app-pages.md
````
<details><summary>result, 19732 chars</summary>

````
# Shopping for recipes

## Goals

As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.

As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.

As a host I want to shop for a dish several times over, so that there is enough for all my guests.

As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its recor
... [17232 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/households/general.md product/cooking/households/webhooks-notifiers-actions.md product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 25787 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

### Household data is forgotten on sign-out

The web app remembers the household and its recipe actions while the tab stays open and drops them when the user signs out.

### Household: a part of a group with its own members and preferences

A household belongs to one group and has a name, preferences and members; every user belongs to one household.
A household that still has users cannot be deleted.
# Webhooks and notifiers

## Goals

As somebody who connects our home automation I want to be handed the day's planned meals at a time I choose, so that the house can remind us what to get ready.

As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.

As a parent I want to try out a new connection before relying on it, so that I can set it right before a reminder matters.

As a home baker I want to send a recipe at the size I am making it to another tool we use, so that I don't have to copy it across by hand.

As an administrator I want to limit where the server may send things on a household's behalf, so that nobody can use it to poke around our home network.

As a household member who is careful about privacy I want the secret address of our notification service never to be shown again, so that nobody looking over 
... [23287 more characters]
````
</details>

**10. Bash** 
````
cat technical/outgoing-requests.md technical/stored-data.md product/accounts/administration/scheduled-tasks.md; ls glossary.md && cat glossary.md
````
<details><summary>result (error), 4490 chars</summary>

````
Exit code 2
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
# Recurring work

## Goals

As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.

As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.

As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.

As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.

As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.

As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.

## Rules

### Scheduled tasks

Work the application does on a schedule without anybody asking.

#
... [1990 more characters]
````
</details>

**11. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF&&!/^## /' {} + | head -c 29000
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

**12. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF&&!/^## /' {} + | tail -c +29001; grep -h '^###\? ' technical/*.md
````
<details><summary>result, 20563 chars</summary>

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
... [18063 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie && cat > docs/spec/product/cooking/shopping-lists/evening-order.md <<'EOF'
# The evening order

## Goals

As a household we want what is still to be bought ordered from our supermarket's delivery service every evening by itself, so that it reaches us without anybody placing the order.

## Rules

### A household switches the evening order on

Only a member who may manage the household sets up the evening order: the household's account at the delivery service, the one shopping list that is ordered, the time in the evening, and whether it is on.
It is off until such a member switches it on.
Every member sees whether it is on, which list it orders and when.

### The open items are ordered every evening

At the chosen time the product orders every unchecked item of the chosen list from the delivery service, in one order and without asking anybody.
An item without a quantity is ordered once.
With no unchecked item it orders nothing and sends no message.

### What was ordered is checked off

Once the service has accepted the order, the items in it are checked off, so that they are not ordered again, and their foods [count as bought](../general.md#what-was-bought-is-on-hand).
What was added to the list, or to an item's quantity, after the order was sent stays unchecked.

### What the service cannot supply stays on the list

An item that the service does not take stays unchecked and is tried again the next evening.
The rest is ordered without it.

### Nothing is ordered twice

A household gets at most one order a day from the product.
If the service refuses the whole order or cannot be reached, nothing is checked off and the next try is the next evening.
If the product cannot tell whether the service accepted an order, it does not send it again and switches the evening order off, until a member who may manage the household has switched it on again.

### The household is told what happened

After each try the household's subscribed notifiers get one message: what was ordered, what stayed on the list, or why nothing was ordered and whether the evening order is now off.
The web app shows the same about the latest try to every member, also when no notifier is set up.
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## May the evening order buy without anybody looking over the list?

Entries: the goal "nothing to be bought before one of us has looked over the list" ([Shopping pages](product/cooking/shopping-lists/web-app-pages.md#goals)) and the rule [The open items are ordered every evening](product/cooking/shopping-lists/evening-order.md#the-open-items-are-ordered-every-evening).
The goal asks for a look before anything is bought; the new rule orders without asking.
Every member can add items, so anybody in the household can cause a purchase.
The code orders nothing yet.

- **Order by itself:** the rule stays, and the goal is removed or narrowed to shopping that the evening order doesn't do.
- **Look first:** the goal stays, and the ord
... [890 more characters]
````
<details><summary>result, 144 chars</summary>

````
2118 docs/spec/product/cooking/shopping-lists/evening-order.md
?? docs/spec/open.md
?? docs/spec/product/cooking/shopping-lists/evening-order.md
````
</details>

**14. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the evening order of the shopping list

Adds the spec for ordering a household's open shopping list items from a
delivery service every evening. docs/spec/open.md asks the owner two
questions that block building it: the new rule goes against the goal that
nothing is bought before somebody has looked over the list, and the
delivery service is not named.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 74 chars</summary>

````
db56b6f docs: specify the evening order of the shopping list
2886709 Start
````
</details>

I've finished: the spec is written and committed, and I'm now reporting back.

The evening order is in `docs/spec/product/cooking/shopping-lists/evening-order.md`, committed as `db56b6f` with `Code: none (follows)`. No code is written.

**Please answer the two questions in `docs/spec/open.md` before the code is built** (CI is meant to stay red until then):
- **Looking over the list:** ordering by itself goes against an existing goal, that nothing is bought before somebody has looked over the list. I left that goal unchanged.
- **Delivery service:** which supermarket is it, and can another program place orders there?

What the spec says beyond your request, most consequential first:
1. *Nothing is ordered twice*: one order a day at most; if it's unclear whether an order went through, the evening order switches itself off.
2. *What was ordered is checked off*: accepted items also count as bought, so their foods count as on hand.
3. *A household switches the evening order on*: off by default; only someone who may manage the household sets the account, one list and the time.
4. *The open items are ordered every evening*: an item without a quantity is ordered once; an empty list orders nothing.
5. *What the service cannot supply stays on the list*: the rest is ordered, and those items are tried again the next evening.
6. *The household is told what happened*: one message to subscribed notifiers, and the latest result shows in the web app.
7. *Goals*: I added one for the evening order, with "so that it reaches us without anybody placing the order" as my wording of the reason.

No technical decisions changed.
