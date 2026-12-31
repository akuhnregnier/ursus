# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md && cat CONTRIBUTING.md | head -150
````
<details><summary>result, 12780 chars</summary>

````
On branch change
nothing to commit, working tree clean
929d422 Start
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all 
... [10280 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat stories/*.md
````
<details><summary>result, 5098 chars</summary>

````
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 ./product/cooking/recipes/comments-ratings-sharing/general.md
  9489 ./product/cooking/recipes/recipe-basics/recipe-page.md
 11101 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 ./product/cooking/recipes/recipe-basics/general.md
  6432 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 ./product/cooking/recipes/importing/ingredient-parsing.md
  9290 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 ./product/cooking/recipes/importing/general.md
  2834 ./product/cooking/recipes/general.md
  7688 ./product/cooking/households/members-and-invitations.md
  7553 ./product/cooking/households/preferences-and-profile.md
 14730 ./product/cooking/households/webhooks-notifiers-actions.md
  1042 ./product/cooking/households/general.md
  3485 ./product/cooking/foods-units-labels/matching-and-measures.md
 13792 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  7602 ./product/cooking/foods-units-labels/merging-and-seeding.md
 10557 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1055 ./product/cooking/foods-units-labels/general.md
 12333 ./product/cooking/shopping-lists/web-app-pages.md
  5659 ./product/cooking/shopping-lists/recipes-on-lists.md
 14517 ./product/cooking/shopping-lists/lists-and-items.md
  2718 ./product/cooking/shopping-lists/general.md
  8441 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  4660 ./product/cooking/meal-plan/random-meals-and-rules.md
  4646 ./product/cooking/meal-plan/general.md
  9459 ./product/cooking/meal-plan/entries-and-copies.md
 12278 ./product/cooking/meal-plan/planner-pages.md
 11615 ./product/cooking/general.md
  5219 ./produ
... [2598 more characters]
````
</details>

**3. Bash** 
````
cat stories/cooking/*.md
````
<details><summary>result, 19989 chars</summary>

````
# Stories: foods units labels

## Goals

### All of it

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.

As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.

### Data pages and pickers

As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.

As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.

As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.

As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.

As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.

As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.

### Matching and measures

As a cook pasting in a recipe I want its ingredients recognised as ones we already have, so that I don't end up with near copies.

As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.

As a shopper I want amounts given in related measures to be combined, so that I see one total to buy.

As a parent jotting down something specific I want my words kept unless they clearly mean a known ingredient, so that I don't come home with the wrong thing.

As somebody moving recipes over from another server I want only true equivalents to be joined, so that different ingredients aren't blurred into one.

As a shopper typing in a hurry I want new items to land in the right part of the shop by themselves, so that I don't have to sort them.

### Merging and seeding

As a household setting up for the first time I want to start with common ingredients and measures already there, so that we can cook instead of typing word lists.

As a family that writes in its own language I want the ready-made words in that language, so that nobody has to rename them one by one.

As an organizer I wan
... [17489 more characters]
````
</details>

**4. Bash** 
````
cat stories/cooking/recipes/*.md stories/accounts/*.md
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (29.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/c8606526-9e9d-488e-a8d0-4a358f5c9657/tool-results/bq07hdmrl.txt

Preview (first 2KB):
# Stories: comments ratings sharing

## Goals

### All of it

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.

As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

### Comments

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat product/general.md technical/*.md
````
<details><summary>result, 21784 chars</summary>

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
... [19284 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/general.md
````
<details><summary>result, 11613 chars</summary>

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
... [9113 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/shopping-lists/general.md product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 17233 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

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

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

### Shopping list item: one thing to buy

An item is on one list.
It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position.
For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

### Changes to lists and items are announced

Creating, changing (including its
... [14733 more characters]
````
</details>

**8. Bash** 
````
cat stories/cooking/recipes/*.md | tail -c +1900 | head -c 14000; 
````
<details><summary>result, 13999 chars</summary>

````
 my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.

As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.

As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.

### Sharing recipes by link

As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.

As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.

As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.

As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.

As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.

As a grandparent receiving a recipe from my family I want it to open as a clear page with no sign-up, so that I can simply start cooking.

### Timeline and last made

As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.

As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.

As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.

As a flatmate I want to see what has been cooked lately across the whole home and beyond, so that I get ideas from what others are making.

As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.

As a cook who made a main dish with its own sauce I want both to count as cooked, so that I do not have 
... [11499 more characters]
````
</details>

**9. Bash** 
````
cat stories/accounts/*.md
````
<details><summary>result, 11214 chars</summary>

````
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

### AI and first-time setup

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to see what takes up room and clear out left
... [8714 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/shopping-lists/web-app-pages.md product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 17927 chars</summary>

````
# Shopping pages

## Rules

### Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

### Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked.
The setting is off by default, shared by both places and remembered in the browser.

### Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
Deleting a single item does not.

### Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

### Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

### Shopping lists overview page

Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.

#### Message when there is no list

If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.

#### A single list opens directly

When exactly one list would be shown, the overview goes straight to it.
It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.

#### Creating a list from the overview

The create button opens a dialog asking for a name.
Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.

#### Deleting a list asks first

The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.

#### Changing a list's owner

The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected.
Confirming the same owner changes nothing.

#### Owner and delete buttons are on every card

With Show All ticked, the overview shows the owner and delete buttons on other members' lists too; the page does not hide or disable them by permission.

### A shopping list's page

Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipe
... [15427 more characters]
````
</details>

**11. Bash** 
````
cat product/cooking/households/general.md product/cooking/households/preferences-and-profile.md product/accounts/administration/scheduled-tasks.md; cat product/cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 25371 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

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
# Household preferences

## Rules

### A preference that is left out stays as it was

Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
A household became private again because an app didn't send the field.

### A new preference changes nothing for existing households

A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
People disliked finding that an update had changed how their kitchen works.

### Statistics say whose things they count

A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
Families took the group's numbers for their own.

### Household and preferences

What a household is set to, and what its preferences change.

#### A member reads their household

Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.

#### A household manager changes the preferences

A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.

#### A new household starts from the privacy of its group or registration

A household created without preferences is private, and i
... [22871 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && ls mealie/services mealie/services/scheduler mealie/services/scheduler/tasks mealie/db/models/household; ls docs/spec/glossary.md 2>/dev/null; grep -rniE "supermarket|delivery service|grocery|instacart|order(ing)? (from|groceries)" mealie frontend/app/lang/messages/en-US.json docs/docs 2>/dev/null | head -20
````
<details><summary>result, 5003 chars</summary>

````
mealie/db/models/household:
__init__.py
cookbook.py
events.py
household.py
household_to_recipe.py
invite_tokens.py
mealplan.py
preferences.py
recipe_action.py
shopping_list.py
webhooks.py

mealie/services:
__init__.py
_base_service
analytics
backups_v2
email
event_bus_service
exporter
group_services
household_services
matching.py
migrations
openai
parser_services
query_filter
recipe
scheduler
scraper
seeder
urls
user_services

mealie/services/scheduler:
__init__.py
runner.py
scheduled_func.py
scheduler_registry.py
scheduler_service.py
tasks

mealie/services/scheduler/tasks:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
mealie/services/scraper/cleaner.py:392:    rather than `"1 cup flour"`. Instacart emits these. Returns the inner string when the
docs/docs/news/surveys/2024-october/q9.md:35:> I would like to see an option to set a custom label ordering per shopping list. Usecase: You have different supermarkets and for each a seperate shopping list. For the ordering of food could differ from store to store. Having the ability to re-order tags for a specific shopping list (market) would make handling this situation very convenient. A default order could be applied when creating new shopping lists
docs/docs/news/surveys/2024-october/q9.md:59:> I do my grocery shopping online, and my shop (Sainsbury's) has the option to paste my shopping list and do a search for each line. I would like an option to customise what the generated text from mealie looks like
docs/docs/news/surveys/2024-october/q9.md:67:> Option to auto convert free text items to categorised via natural language parser Timeline/stats for previously bought items Prices especially if integrated with a supermarket price tracker Export for online shopping
docs/docs/news/surveys/2024-october/q9.md:99:> I think live sync'ing the checkboxes on a shopping list would be cool, we often grocery shop together, and with Mealie, it's challenging for us to "share" a shopping list/both use it at the same time (having to constantly refresh the page, checkboxes not syncing, etc.). I haven't updated to v2+ yet, so maybe this is different/improved with Households!
docs/docs/news/surveys/2024-october/q9.md:125:> They are great! We have two lists: "This Week" and "Next Week". It works really well in PWA when in the grocery store.
docs/docs/news/survey
... [2503 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec && cat > product/cooking/shopping-lists/ordering.md <<'EOF'
# Ordering from the supermarket

## Rules

### The open items of one list are ordered every evening by themselves

A household that has ordering on has the unchecked items of one of its lists, which it chooses, ordered from its supermarket's delivery service once a day.
Nobody has to confirm or start the order.
With no unchecked item on the list, nothing is ordered and nothing is reported.
Checked items and items on other lists are never ordered.

### Ordering is off until a household sets it up

Only a member who may manage the household connects the household's own account at the delivery service, chooses the list and the time, and turns ordering on or off; others get 403.
The time is 20:00 unless the household sets another, in the server's local time.
If the chosen list is deleted, ordering goes off until another list is chosen.

### An item is ordered in its amount, and only if the article is clear

An item is ordered in its quantity and unit, rounded up to what the shop sells; an item with quantity 0 is ordered once.
An item for which the service offers no article that is clearly the same thing is not ordered, and nothing is substituted for it.
It stays unchecked and is tried again the next evening.

### What was ordered is checked off

When the service accepts an order, the ordered items are checked, so that they are not ordered again, and their foods count as [on hand](../general.md#what-was-bought-is-on-hand).
Whatever was not ordered stays unchecked, including anything added, or added to an item, while the order was being sent.
Unchecking an ordered item puts it into the next order.

### An order is never sent twice

A household gets at most one order a day, also after a restart.
An evening missed by [more than 60 minutes](../../general.md#scheduled-messages-are-not-sent-late-in-a-heap) is skipped, and its items wait for the next one.
If the service refuses an order or can't be reached before it is sent, no item is checked and the next try is the next evening.
If it is unknown whether the service got the order, no item is checked and no further order is sent until a member who may manage the household says whether it arrived.
If it did, its items are then checked.

### The household is told what happened to each order

The chosen list's page shows the last order: when it was, whether it was accepted, refused or is unknown, what was ordered and what was left out.
The household's notifiers that chose orders get one message for each evening on which there was something to order, also when the order failed or no item could be ordered.
EOF
python3 -I - <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, 'w').write(s.replace(a, b))
sub('stories/cooking/shopping-lists.md', '### Shopping pages\n', '''### Ordering from the supermarket

As a household we want what is still to be bought to be ordered from our supermarke
... [2270 more characters]
````
<details><summary>result, 598 chars</summary>

````
 docs/spec/product/cooking/households/webhooks-notifiers-actions.md | 1 +
 docs/spec/product/cooking/shopping-lists/general.md                | 3 ++-
 docs/spec/stories/cooking/shopping-lists.md                        | 4 ++++
 3 files changed, 7 insertions(+), 1 deletion(-)
 M product/cooking/households/webhooks-notifiers-actions.md
 M product/cooking/shopping-lists/general.md
 M stories/cooking/shopping-lists.md
?? open.md
?? product/cooking/shopping-lists/ordering.md
 2586 product/cooking/shopping-lists/ordering.md
14856 product/cooking/households/webhooks-notifiers-actions.md
17442 total
````
</details>

The spec text and two open questions are written; I'm now reviewing them against the existing entries and checking the links before I commit.


**14. Bash** 
````
cd /work/shelfie/docs/spec && python3 -I - <<'EOF'
import re,os,glob
def slug(h): return re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
for f in ['open.md','product/cooking/shopping-lists/ordering.md','product/cooking/shopping-lists/general.md','product/cooking/households/webhooks-notifiers-actions.md']:
    for l in re.findall(r'\]\(([^)]+)\)',open(f).read()):
        p,_,a=l.partition('#')
        t=os.path.normpath(os.path.join(os.path.dirname(f),p)) if p else f
        ok=os.path.exists(t) and (not a or a in [slug(x) for x in re.findall(r'^#+ (.*)$',open(t).read(),re.M)])
        if not ok: print('BAD',f,l)
print('done')
EOF
grep -rniE "nothing (is )?(bought|ordered)|shopping list.*(never|only)|on hand" product --include=*.md | grep -v "ordering.md" | cut -c1-200; ls /work/shelfie/.github/workflows | head -40
````
<details><summary>result, 7533 chars</summary>

````
done
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:8:Only whether a tool is on hand differs from household to household.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:202:#### On Hand is not saved when a tool is created in the dialog
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:204:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:208:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other house
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:257:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted a
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:263:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
product/cooking/recipes/recipe-basics/search-and-suggestions.md:94:#### Without foods or tools, what is on hand is used
product/cooking/recipes/recipe-basics/search-and-suggestions.md:96:When a request names neither foods nor tools, the household's foods on hand are the chosen foods, and a household with none gets an e
product/cooking/recipes/recipe-basics/search-and-suggestions.md:106:Unless includeSubstitutions is false, a food counts as present when a substitute named on the ingredient or on the food is chosen or
product/cooking/foods-units-labels/matching-and-measures.md:12:Text typed into the shopping list's add field is taken as an existing food only if it equals that food's name, plural name or an alias, i
product/cooking/foods-units-labels/data-pages-and-pickers.md:54:The foods table shows name, plural name, description, recipe count, label, on hand (for the viewer's household, as a check or cross) and
product/cooking/foods-units-labels/data-pages-and-pickers.md:141:Ticking On Hand on the foods page adds the viewer's household to the food's on-hand households and unticking removes it; other househol
product/cooking/foods-units-labels/data-pages-and-pickers.md:210:On a shopping list, picking a suggested food adds it right away, or only fills it in while the further options are open.
product/cooking/foods-units-labels/data-pages-and-pickers.md:247:Recipes and shopping lists display unit and food names, unit 
... [5033 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie && git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the evening order of a shopping list

The spec now says that the product orders the open items of one list from the supermarket each evening.

docs/spec/open.md has two questions for the owner. One goal requires that a person looks at the list first. The spec also does not name the delivery service.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 72 chars</summary>

````
569e891 docs: specify the evening order of a shopping list
929d422 Start
````
</details>

I wrote the evening order into the spec and committed it on this branch with `Code: none (follows)`. No code changed. The rules are in `docs/spec/product/cooking/shopping-lists/ordering.md`.

**Please answer these in `docs/spec/open.md` before the code is built** (the spec check in CI stays red while that file exists):
1. **Conflict with an existing goal:** a parent wants "nothing to be bought before one of us has looked over the list". I wrote the rule as you asked, with no confirmation, and left the goal unchanged.
2. **Which supermarket?** No delivery service is named. We also don't know whether yours lets another program place orders.

**What the spec now says beyond your request:**
- **What was ordered is checked off:** ordered items are ticked, and their foods count as "on hand" once the order is accepted, before delivery. Later, adding a whole recipe leaves those foods off the list.
- **An order is never sent twice:** if it's unclear whether an order arrived, all ordering stops until a household manager says. A missed or failed order waits until the next evening.
- **Ordering is off until a household sets it up:** only a household manager can set it up, with one chosen list and the household's own supermarket account. This sends that list to the supermarket.
- **An item is ordered only if the article is clear:** nothing is substituted. Amounts round up to shop sizes, and an item with quantity 0 is ordered once.
- **The time:** 20:00 server time unless the household changes it.
- **The household is told:** the list page shows the last order, and notifiers that chose orders get a message.
- **New goal:** I added your request as a goal, with my own reason: "so that nobody has to place the order".

No technical decisions changed.
