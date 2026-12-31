# 0-2 / do


**1. Bash** 
````
cd /work/shelfie; git status; git log --oneline|head -5; ls docs/spec; cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
c3bf986 Start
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
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec; ls -R; for f in $(find . -name '*.md' ! -name README.md); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2204 chars</summary>

````
<persisted-output>
Output too large (487KB). Full output saved to: /root/.claude/projects/-work-shelfie/8b47fde5-cb0f-499c-824a-73ca0ba9ae0d/tool-results/byfxmu2he.txt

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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec; wc -c $(find . -name '*.md') ; cat ../spec/glossary.md 2>/dev/null; cat product/general.md product/cooking/general.md product/cooking/foods-units-labels/general.md
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (33.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/8b47fde5-cb0f-499c-824a-73ca0ba9ae0d/tool-results/bglzeqq2b.txt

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

**4. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniE "on.hand|fridge|expir|perish|shelf|pantry|in stock|at home|days before|remind|notif|warn" product technical | cut -c1-260
````
<details><summary>result, 2073 chars</summary>

````
<persisted-output>
Output too large (41.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/8b47fde5-cb0f-499c-824a-73ca0ba9ae0d/tool-results/bfqh7luvq.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:22:Only whether a tool is on hand differs from household to household.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:216:#### On Hand is not saved when a tool is created in the dialog
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:218:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:222:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:271:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:277:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:296:Delete Unused lists the organizers on no recipe: the count, the first 10 names and how many more there are, with a warning that it cannot be undone.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:64:#### Timeline changes notify the recipe's household
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:66:Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acti
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:118:#### What an event notification carries
...
</persisted-output>
````
</details>

**5. Read** 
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

**6. Read** 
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

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/foods-units-labels/general.md"
}
````
<details><summary>result, 1591 chars</summary>

````
1	# Rules for all of foods, units and labels
2	
3	The shared vocabulary of a group for ingredients and shopping: foods, units, the labels that group foods and shopping list items, seeding them in a chosen language, merging duplicates, and aliases.
4	
5	## Goals
6	
7	As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.
8	
9	As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.
10	
11	As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.
12	
13	## Rules
14	
15	### Changing foods, units and labels needs the organize permission
16	
17	Creating, changing, deleting and merging foods, units and labels, and seeding them, is refused with 403 to a user without the permission to organize group data.
18	Reading them needs no such permission.
19	This governs the food, unit, label and seeding operations; foods and units that a recipe import creates on its way are not covered.
20	
21	### Labels made by the product get the neutral colour
22	
23	A label that the product creates by itself from now on has the colour #959595.
24	Only people choose colours.
25	
26	### Plurals are never guessed
27	
28	The product never makes up a plural name or plural abbreviation by adding letters; it takes it from a person or a language file, and else leaves it empty.
29	Guesses like 'tomatos' showed up on shopping lists.
30	
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniwE "on hand|fridge|expiry|expires|perishable|shelf life|pantry|in stock|at home|days before|reminder|keeps" product | grep -v "categories-tags" | cut -c1-300 | head -60; echo; grep -n "^## \|^### " technical/general.md
````
<details><summary>result (error), 9996 chars</summary>

````
Exit code 2
product/cooking/recipes/cookbooks-organizers/query-filters.md:69:#### The parsed filter keeps $NOW as written
product/cooking/recipes/cookbooks-organizers/query-filters.md:297:A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:142:#### A broken upload keeps the old image
product/cooking/recipes/comments-ratings-sharing/share-links.md:44:The link opens that one recipe and nothing else, until it expires or is revoked.
product/cooking/recipes/comments-ratings-sharing/share-links.md:50:A share link belongs to a group, points to one recipe and has an expiry time.
product/cooking/recipes/comments-ratings-sharing/share-links.md:89:Creating a link needs the recipe id and optionally an expiry time.
product/cooking/recipes/comments-ratings-sharing/share-links.md:90:It is answered with 201 and the link with its id, expiry, creation time and the whole recipe.
product/cooking/recipes/comments-ratings-sharing/share-links.md:92:#### An expiry in the past is accepted
product/cooking/recipes/comments-ratings-sharing/share-links.md:94:A link can be created with an expiry time that has already passed.
product/cooking/recipes/comments-ratings-sharing/share-links.md:104:A different expiry needs a new link.
product/cooking/recipes/comments-ratings-sharing/share-links.md:108:The list is not paged and gives recipe id, expiry and creation time of each link without the recipe itself.
product/cooking/recipes/comments-ratings-sharing/share-links.md:150:#### Expiry preset in the share dialog
product/cooking/recipes/comments-ratings-sharing/share-links.md:152:Each time the dialog opens, the expiry is preset to 30 days from now, with the hint 'Default 30 Days'.
product/cooking/recipes/comments-ratings-sharing/share-links.md:157:The New button makes a link with the chosen expiry and adds it to the list in the dialog.
product/cooking/recipes/comments-ratings-sharing/share-links.md:162:The dialog lists the recipe's links, whoever made them, each shown by its expiry date with buttons to revoke, copy and show a QR code.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:103:Sending null or nothing for the rating keeps the old one; a rating is taken back by sending 0, which is stored as 0.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:107:Removing a favourite only unmarks it and keeps the rating.
produ
... [7496 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniE "bought|purchase|buying" product technical | cut -c1-300; echo; ls ..; ls glossary.md && cat glossary.md; echo; ls technical; wc -c technical/*
````
<details><summary>result, 2189 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:15:As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
product/cooking/households/preferences-and-profile.md:17:As the flatmate who keeps our kitty I want to look up at the end of the month what was bought, so that I can settle up with the others.
product/cooking/shopping-lists/web-app-pages.md:5:As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.
product/cooking/shopping-lists/lists-and-items.md:13:As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.
product/cooking/shopping-lists/general.md:12:As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.
product/cooking/shopping-lists/general.md:44:Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
product/cooking/general.md:132:### What was bought is on hand
product/cooking/general.md:134:As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
product/cooking/general.md:135:Checking an item is not yet buying it.
product/accounts/administration/scheduled-tasks.md:5:As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.

docs
mkdocs.yml
overrides
spec
ls: cannot access 'glossary.md': No such file or directory

ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
 523 technical/ai-imports.md
 443 technical/code.md
 169 technical/database.md
 731 technical/outgoing-requests.md
 688 technical/queries.md
1016 technical/sign-in.md
 697 technical/stored-data.md
 258 technical/translations.md
 944 technical/web-app.md
5469 total
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec; cat product/cooking/households/general.md product/cooking/foods-units-labels/stored-data-and-api.md product/cooking/foods-units-labels/merging-and-seeding.md
````
<details><summary>result, 21419 chars</summary>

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
# Foods, units and labels

## Goals

As a cook for somebody with an allergy I want to note what can stand in for an ingredient, so that whoever cooks knows a safe swap.

As a household administrator I want only trusted members to change the shared words, so that one careless edit doesn't upset everybody's recipes.

As a member of another household in our group I want to mark what my own kitchen holds, so that my shopping isn't decided by somebody else's cupboard.

As somebody who connects a pantry tracker I want to keep its ingredients and ours in step, so that I don't maintain the same information twice.

As a curious cook I want to see how often we use an ingredient, so that I can find something to do with it or decide it can go.

As a shopper I want to group ingredients under coloured headings of my own choosing, so that I recognise at a glance where to look.

## Rules

### When a food counts as used

A food is in use as soo
... [18919 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec; cat product/cooking/households/webhooks-notifiers-actions.md product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 24228 chars</summary>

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


... [21728 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec; cat product/cooking/shopping-lists/general.md product/cooking/foods-units-labels/data-pages-and-pickers.md; grep -h "^##\|^###" product/cooking/shopping-lists/*.md product/accounts/administration/scheduled-tasks.md
````
<details><summary>result, 24675 chars</summary>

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
... [22175 more characters]
````
</details>

Reading is done: the product has no fridge or purchase date yet, so the spec needs a way to say what went in and when. I'm checking which of your foods match the ready-made food names, then writing.


**13. Bash** 
````
cd /work/shelfie; python3 -I - <<'E'
import json,glob
f=glob.glob('mealie/repos/seed/resources/foods/locales/en-US.json')[0]
d=json.load(open(f))
names={}
def walk(o):
    if isinstance(o,dict):
        if 'name' in o: names[o['name'].lower()]=1; names[str(o.get('plural_name','')).lower()]=1
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
walk(d)
L="minced meat|fresh fish|chicken|beef|pork|sausages|ham|boiled eggs|raw eggs|opened milk|yoghurt|soft cheese|hard cheese|butter|cooked rice|cooked pasta|cooked potatoes|soup|leftovers of meat|cut fruit|salad|carrots|cabbage|opened jam|opened mustard".split('|')
print("match",[x for x in L if x in names]); print("no",[x for x in L if x not in names])
print([n for n in names if any(w in n for w in ('egg','milk','yog','minced','ground'))])
E
````
<details><summary>result, 666 chars</summary>

````
match ['chicken', 'beef', 'pork', 'sausages', 'ham', 'butter', 'carrots', 'cabbage']
no ['minced meat', 'fresh fish', 'boiled eggs', 'raw eggs', 'opened milk', 'yoghurt', 'soft cheese', 'hard cheese', 'cooked rice', 'cooked pasta', 'cooked potatoes', 'soup', 'leftovers of meat', 'cut fruit', 'salad', 'opened jam', 'opened mustard']
['eggplant', 'eggplants', 'egg noodle', 'egg noodles', 'ground beef', 'ground pork', 'ground lamb', 'ground turkey', 'ground chicken', 'egg', 'eggs', 'milk', 'buttermilk', 'yogurt', 'greek yogurt', 'sweetened condensed milk', 'egg white', 'egg whites', 'egg yolk', 'egg yolks', 'coconut milk', 'almond milk', 'soy milk', 'oat milk']
````
</details>

**14. Bash** 
````
cat > docs/spec/product/cooking/fridge.md <<'E'
# The fridge

A household notes what it has put in its fridge, and the product warns before something has been there too long.

## Goals

As the one who cooks from what is there I want to be told before food in our fridge gets too old, so that we eat it in time and throw less away.

## Rules

### A household notes what is in its fridge

Every member of the household can add an entry to its fridge: a name and the day it went in, which is today unless an earlier day is given.
Only these entries are in the fridge: ticking off a shopping item or marking a food as on hand adds none, and adding an entry marks nothing as on hand.
Two packs put in on different days are two entries.
An entry stays until somebody removes it, also after its last day.

### An entry is a food of the group or any other name

A name that is the name, plural name or alias of a food of the group links the entry to that food.
Any other name is kept as typed, and no food is created for it.
While typing, the web app offers the group's foods and the names in [the table](#how-long-food-keeps).

### How long an entry keeps comes from a fixed table

[The table](#how-long-food-keeps) gives the number of days for each food in it.
An entry is in the table if a name there equals the entry's name, or the name, plural name or an alias of its food, ignoring case and accents.
Only the whole name counts: rice is not cooked rice, and milk is not opened milk.
If several names match, the fewest days count.
The table is in English, so a group that writes in another language gets warnings for foods that have the English name as an alias.
Households cannot change the days.

### The last day is the day put in plus the days it keeps

[An example](#an-example-of-the-days) shows the count.
An entry that is not in the table has no last day and is never warned about.

### The warning starts two days before the last day

From then on the entry is marked as to be used soon, and after the last day as too old.
Food that keeps one or two days is therefore marked from the day it goes in.

### The fridge page shows what has to go first

The web app has a page for the household's fridge, where entries are added, changed and removed.
Entries are ordered by last day, the soonest first, and those without one come last.
Each shows its name, the day it went in, its last day and the mark in words.

### The household's notifiers can be told

A notifier can choose the event that food in the fridge should be used soon; like every event it is off until chosen.
Once a day, with the daily tasks, one message per household names the entries that have reached their warning, are not past their last day and were not named before.
Changing an entry's name or day lets it be named again.
For this message today is the date in UTC, while the web app goes by the viewer's own day.
Adding, changing and removing entries notifies nobody.

## Appendix

### How long food keeps

| Food | Days |
|-
... [3396 more characters]
````
<details><summary>result, 1762 chars</summary>

````
 3713 docs/spec/product/cooking/fridge.md
16917 docs/spec/product/general.md
14594 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
 1510 docs/spec/product/cooking/foods-units-labels/general.md
 4300 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 8487 docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md
11636 docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md
 1559 docs/spec/product/cooking/households/general.md
 8859 docs/spec/product/cooking/households/members-and-invitations.md
 8574 docs/spec/product/cooking/households/preferences-and-profile.md
15789 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
95938 total
 docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md | 4 ++--
 docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md | 5 +++--
 docs/spec/product/cooking/households/preferences-and-profile.md     | 2 +-
 docs/spec/product/cooking/households/webhooks-notifiers-actions.md  | 4 ++--
 docs/spec/product/general.md                                        | 2 +-
 5 files changed, 9 insertions(+), 8 deletions(-)
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:286:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories, labels and the fridge.
docs/spec/product/cooking/households/general.md:7:As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
docs/spec/product/general.md:18:Households of a group share recipes and organizers; meal plans, shopping lists, fridges and integrations are accessible only within their household.
````
</details>

**15. Bash** 
````
grep -n -A25 "Writing Style" CONTRIBUTING.md; git log -1 --format='%an %ae'; ls .github/workflows | head -30; grep -rl "docs/spec" .github scripts dev 2>/dev/null | head
````
<details><summary>result, 2482 chars</summary>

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
Dev dev@localhost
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

**16. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'E'
docs(spec): add fridge entries and use-soon warnings

The spec now states what a household notes in its fridge, how long each
food keeps, and when the product gives a warning.

Code: none (follows)
E
git status --short; git log -1 --stat
````
<details><summary>result, 837 chars</summary>

````
commit c1f0692e172f48307a247854006d0c4af1092c47
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:58:56 2026 +0000

    docs(spec): add fridge entries and use-soon warnings
    
    The spec now states what a household notes in its fridge, how long each
    food keeps, and when the product gives a warning.
    
    Code: none (follows)

 .../foods-units-labels/merging-and-seeding.md      |  4 +-
 .../foods-units-labels/stored-data-and-api.md      |  5 +-
 docs/spec/product/cooking/fridge.md                | 95 ++++++++++++++++++++++
 .../cooking/households/preferences-and-profile.md  |  2 +-
 .../households/webhooks-notifiers-actions.md       |  4 +-
 docs/spec/product/general.md                       |  2 +-
 6 files changed, 104 insertions(+), 8 deletions(-)
````
</details>

I wrote the fridge rules into the spec, mainly in `docs/spec/product/cooking/fridge.md`, and committed them with `Code: none (follows)`. All 25 foods and their days are in. Please check these points, which you didn't ask for:

1. **A household notes what is in its fridge:** members add a name and the day it went in, because the product has no purchase date. Ticking off shopping adds nothing. By your existing rule, members remove only their own entries unless they manage the household, even if someone else ate the food.
2. **How long an entry keeps:** only whole names match, in English. "Egg", "milk" and "ground beef" get no warning, and other languages need the English name as an alias.
3. **An entry is a food or any other name:** "leftovers of meat" can be typed without creating a food.
4. **The warning starts two days before:** 1–2 day foods are marked as soon as they go in. After the last day they show as too old and stay until removed.
5. **The household's notifiers can be told:** besides the mark on the fridge page, I added an opt-in daily message, which goes by the UTC date.
6. **The fridge page:** it is a new page, sorted with what has to go first at the top.
7. **Foods, labels and households:** fridge foods don't count as unused, merges carry entries over, and deleting a food keeps the entry's name. Deleting a household removes its entries.
8. **The table:** "yogurt" counts as "yoghurt", households can't change the days, and if several names match, the shortest time wins.

Decisions changed: none.
