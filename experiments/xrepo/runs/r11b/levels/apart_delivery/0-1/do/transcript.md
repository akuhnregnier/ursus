# 0-1 / do


**1. Bash** 
````
git status && git branch --show-current && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7237 chars</summary>

````
On branch change
nothing to commit, working tree clean
change
cef5558 Start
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sente
... [4737 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && ls . docs && cat $(find docs/spec/product docs/spec/technical docs/spec/stories -name 'general*.md') docs/spec/glossary.md 2>/dev/null; echo ----; grep -rn '^##\|^###' docs/spec --include=*.md | grep -v 'spec/README'
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (290.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/12327578-c479-46fe-b84d-e6f7b37fec1d/tool-results/biw36wcn3.txt

Preview (first 2KB):
 12457 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
  9489 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 11101 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 docs/spec/product/cooking/recipes/recipe-basics/general.md
  6432 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
  9290 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 docs/spec/product/cooking/recipes/importing/general.md
  2834 docs/spec/product/cooking/recipes/general.md
  7688 docs/spec/product/cooking/households/members-and-invitations.md
  7553 docs/spec/product/cooking/households/preferences-and-profile.md
 14730 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1042 docs/spec/product/cooking/households/general.md
  3485 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 13792 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | grep -iE 'shop|list|webhook|household|general|open|gloss|plan' 
````
<details><summary>result, 1444 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/recipe-basics/general.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/households/general.md
./product/cooking/foods-units-labels/general.md
./product/cooking/shopping-lists/web-app-pages.md
./product/cooking/shopping-lists/recipes-on-lists.md
./product/cooking/shopping-lists/lists-and-items.md
./product/cooking/shopping-lists/general.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/general.md
./product/cooking/public-access/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/general.md
./product/accounts/users/general.md
./product/accounts/general.md
./product/general.md
./stories/cooking/recipes/general.md
./stories/cooking/households.md
./stories/cooking/meal-plan.md
./stories/cooking/shopping-lists.md
./stories/cooking/general.md
./stories/accounts/general.md
./stories/general.md
````
</details>

**4. Bash** 
````
cat product/general.md product/cooking/general.md product/cooking/shopping-lists/general.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/12327578-c479-46fe-b84d-e6f7b37fec1d/tool-results/bkvmu6rqh.txt

Preview (first 2KB):
# Rules for the whole product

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

#### What the product picks for removal, it shows first

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 14515 chars</summary>

````
# Lists and items

## Rules

### Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

### A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

### Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

### Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

### New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

### One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.

### Checking says the state it wants

Every further call that checks items takes checked as true or false and never flips the current state.
Two people tapping the same item unchecked it again.

### A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

### A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.

### A label order is sent complete

Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays.
Partial updates left two label
... [12015 more characters]
````
</details>

**6. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/cooking/shopping-lists.md stories/cooking/households.md; ls technical; cat technical/general*.md; cat glossary.md open.md
````
<details><summary>result (error), 8456 chars</summary>

````
Exit code 1
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: shopping lists

## Goals

### All of it

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

### Lists and items

As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.

As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.

As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.

As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.

As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.

As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.

As 
... [5956 more characters]
````
</details>

**7. Bash** 
````
cat product/general.md
````
<details><summary>result, 16315 chars</summary>

````
# Rules for the whole product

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

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field add
... [13815 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/general.md product/cooking/shopping-lists/general.md product/cooking/households/general.md
````
<details><summary>result, 15373 chars</summary>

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
... [12873 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 14729 chars</summary>

````
# Webhooks and notifiers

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

A webhook or notifier created in the web app is enabled from the start.

### A host name with an internal address is refused

A host name is refused if any address it resolves to is internal and not allowed.

### Integrations

Webhooks, notifications and recipe actions, which send data of a household to addresses that people enter.

#### Webhooks and recipe actions do not reach local addresses unless allowed

Requests that the server sends to an address entered for a webhook or a recipe action do not go to local, private or otherwise internal targets, unless the server admin allows the host with HTTP_ALLOW_LIST.
A host in HTTP_DISALLOW_LIST is refused, even when it is also allowed.

#### A household keeps webhooks

Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time.
A time given with a time zone is kept as the UTC time of day.

#### A webhook
... [12229 more characters]
````
</details>

**10. Bash** 
````
cat technical/outgoing-requests.md technical/stored-data.md; grep -h '^###\|^##\|^####' product/cooking/shopping-lists/web-app-pages.md product/cooking/shopping-lists/recipes-on-lists.md product/cooking/households/preferences-and-profile.md product/cooking/households/members-and-invitations.md
````
<details><summary>result, 7945 chars</summary>

````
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
## Rules
### Lists are offered by name, all at once
### Only your own lists unless Show All is ticked
### Actions on many items or a whole list ask first
### Dragging on touch screens needs a short hold
### Item changes show before they are saved
### Shopping lists overview page
#### Message when there is no list
#### A single list opens directly
#### Creating a list from the overview
#### Deleting a list asks first
#### Changing a list's owner
#### Owner and delete buttons are on every card
### A shopping list's page
#### List page header
#### Nothing is shown until the list has loaded
#### Unchecked items are grouped by label
#### Same foods are kept together
#### Reordering items by dragging
#### Checked items are folded away
#### A checked item can only be unchecked on its row
#### Swiping checks an item
#### Checking off can be undone
#### Deleting one item is immediate
#### Checking all items
#### Unchecking all items
#### Deleting checked items
#### Copying the list
#### No heading for a wholly unlabelled list
#### Reorder Labels dialog
#### Manage 
... [5445 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -rniE 'instacart|bring!|grocery|delivery service|supermarket|checkout' --include=*.py --include=*.md --include=*.vue mealie docs/spec frontend/app/pages 2>/dev/null | head -20; grep -rniE 'order' docs/spec/product/cooking/shopping-lists | head -5
````
<details><summary>result, 1030 chars</summary>

````
mealie/services/scraper/cleaner.py:392:    rather than `"1 cup flour"`. Instacart emits these. Returns the inner string when the
docs/spec/product/cooking/shopping-lists/web-app-pages.md:25:Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:64:The header has an All Lists button back to the overview, the list's name, and buttons for copying, checking all items and a menu with Reorder Labels and Manage Labels; a search button joins them on long lists.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:73:Items without a label come first under “No Label”, the others follow the list's label order, and labels without items get no section.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:78:This stops once you reorder items by hand, until you leave the page.
docs/spec/product/cooking/shopping-lists/web-app-pages.md:80:#### Reordering items by dragging
````
</details>

I've read the spec and am writing the new part now. One existing goal says nothing should be bought before someone has looked over the list, so I'll record that conflict as a question for the owner.


**12. Bash** 
````
grep -n -A30 'Writing Style' CONTRIBUTING.md | head -50
````
<details><summary>result, 2456 chars</summary>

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
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec && cat > product/cooking/shopping-lists/ordering-for-delivery.md <<'EOF'
# Ordering for delivery

## Rules

### A household has one list ordered every evening

The unchecked items of one shopping list that the household chooses are ordered from the supermarket's delivery service every day at a time the household chooses, without anybody doing anything.
Its other lists are never ordered.
When the list has no unchecked item, nothing is ordered and nobody is told.

### Ordering is off until a household manager sets it up

A household orders nothing until somebody who may manage the household has connected its account with the delivery service, chosen the list and the time and switched ordering on, on the household's settings page.
Only they can change these or switch ordering off; others get 403.
Deleting the chosen list switches ordering off.

### An accepted order checks off what it holds

When the service accepts an order, the items it holds are checked, so that they are not ordered again, and their foods are [on hand](../general.md#what-was-bought-is-on-hand).
An item for which the service offers no product stays unchecked.
What is added to the list while the order is being sent stays unchecked, and so does the amount by which an item was raised meanwhile.

### Nothing is ordered twice

A household's list is ordered at most once a day, also after a restart.
An order that the service refused, or that never reached it, leaves the items unchecked and is tried again no sooner than the next evening.
When it is unknown whether the service got an order, ordering pauses until a household manager has said whether it did; if it did, its items are checked as for an accepted order.

### The household is told how each order went

Every member can see for each order when it was sent, whether it was accepted, refused or is unknown, what it held and what was left out.
Each order, also a failed one, sends one [notification](../households/webhooks-notifiers-actions.md#an-event-notifies-the-households-subscribed-notifiers) to the notifiers that chose shopping orders.
EOF
python3 - <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, 'w').write(s.replace(a, b))
sub('product/cooking/shopping-lists/general.md', 'checks items off and orders them by label.', 'checks items off and sorts them by label, and can have one list [ordered for delivery](ordering-for-delivery.md).')
sub('product/cooking/households/webhooks-notifiers-actions.md', 'shopping lists, cookbooks, tags, categories and labels.\nAll have create, update and delete, except users, which has only a new user joining.', 'shopping lists, shopping orders, cookbooks, tags, categories and labels.\nAll have create, update and delete, except users, which has only a new user joining, and shopping orders, which has only an order sent or failed.')
sub('stories/cooking/shopping-lists.md', '### Shopping pages\n', '### Ordering for delivery\n\nAs a house
... [1695 more characters]
````
<details><summary>result, 540 chars</summary>

````
 docs/spec/product/cooking/households/webhooks-notifiers-actions.md | 4 ++--
 docs/spec/product/cooking/shopping-lists/general.md                | 2 +-
 docs/spec/stories/cooking/shopping-lists.md                        | 4 ++++
 3 files changed, 7 insertions(+), 3 deletions(-)
 M docs/spec/product/cooking/households/webhooks-notifiers-actions.md
 M docs/spec/product/cooking/shopping-lists/general.md
 M docs/spec/stories/cooking/shopping-lists.md
?? docs/spec/open.md
?? docs/spec/product/cooking/shopping-lists/ordering-for-delivery.md
````
</details>

**14. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the evening order to the delivery service

The spec now says that the product orders the unchecked items of one
shopping list each evening. docs/spec/open.md holds two questions for
the owner. The code must wait for the answers.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 77 chars</summary>

````
688eb98 docs: specify the evening order to the delivery service
cef5558 Start
````
</details>

I added the evening order to the spec and committed it with `Code: none (follows)`. No code changed. **The code can't be built until you answer two questions** in `docs/spec/open.md`, and CI stays red while that file exists:

1. **This goes against an existing goal:** "nothing to be bought before one of us has looked over the list". You can drop the goal, have a member confirm each order, or warn the household so someone can stop it.
2. **Which delivery service?** It isn't named. We need to know whether it lets programs place orders, how payment and delivery are settled, and how items become products.

The new rules are mainly in `docs/spec/product/cooking/shopping-lists/ordering-for-delivery.md`. These are my additions beyond your request, so please check them:

- **One list:** only a list the household chooses is ordered, at a time it chooses.
- **Spending:** it is off until a household manager sets it up, but then whatever any member adds to that list gets ordered.
- **Accepted order:** its items are checked off and count as on hand, even before delivery.
- **Unclear result:** if we can't tell whether an order arrived, ordering pauses until a manager says.
- **Failures:** a refused or unsent order waits until the next evening. Items with no matching product stay on the list.
- **Visibility:** every member can see what each order held, and each sent or failed order can send a notification.

No technical decisions changed. I also added a matching goal to the shopping-list stories and updated the list of notification choices.
