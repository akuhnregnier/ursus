# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
b15d2b4 Start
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, o
... [4730 more characters]
````
</details>

**2. Bash** 
````
find docs/spec CONTRIBUTING.md -type f | xargs wc -c; cat docs/spec/glossary.md 2>/dev/null; ls .github/workflows; grep -rn "Code: none" .github CONTRIBUTING.md scripts dev 2>/dev/null | head
````
<details><summary>result, 5451 chars</summary>

````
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
  7602 docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md
 10557 docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md
  1055 docs/spec/product/cooking/foods-units-labels/general.md
 12333 docs/spec/product/cooking/shopping-lists/web-app-pages.md
  5659 docs/spec/product/cooking/shopping-lists/recipes-on-lists.md
 14517 docs/spec/product/cooking/shopping-lists/lists-and-items.md
  2718 docs/spec/product/cooking/shopping-lists/general.md
  8441 docs/spec/product/cooking/meal-plan/feed-webhooks-and-histo
... [2951 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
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

**4. Bash** 
````
cat product/cooking/general.md product/cooking/shopping-lists/general.md stories/general.md stories/cooking/general.md stories/cooking/shopping-lists.md
````
<details><summary>result, 18792 chars</summary>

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
... [16292 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/shopping-lists/lists-and-items.md product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 20166 chars</summary>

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
... [17666 more characters]
````
</details>

**6. Bash** 
````
cat technical/*.md; ls technical; cat product/cooking/households/general.md product/cooking/households/webhooks-notifiers-actions.md; cat /work/shelfie/CONTRIBUTING.md
````
<details><summary>result, 26838 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor'
... [24338 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -rniE "delivery|supermarket|instacart|grocery|order(ing)? online" docs/spec mealie --include=*.md --include=*.py | head -20; grep -n "^##\|^###" docs/spec/product/cooking/households/preferences-and-profile.md docs/spec/product/accounts/administration/scheduled-tasks.md; cat docs/spec/product/accounts/administration/scheduled-tasks.md
````
<details><summary>result, 7996 chars</summary>

````
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:16:Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:107:### Webhook calls and delivery
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:164:### Notifier calls and notification delivery
docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md:116:Checks run every 5 minutes, so delivery can lag by about that much.
docs/spec/product/accounts/administration/managing-users-and-households.md:253:It starts the ordinary forgotten-password mail, which makes its own link rather than sending the shown one, and reports "Email sent" as soon as the request is accepted, even if delivery later fails.
mealie/services/scraper/cleaner.py:392:    rather than `"1 cup flour"`. Instacart emits these. Returns the inner string when the
docs/spec/product/cooking/households/preferences-and-profile.md:3:## Rules
docs/spec/product/cooking/households/preferences-and-profile.md:5:### A preference that is left out stays as it was
docs/spec/product/cooking/households/preferences-and-profile.md:10:### A new preference changes nothing for existing households
docs/spec/product/cooking/households/preferences-and-profile.md:15:### Statistics say whose things they count
docs/spec/product/cooking/households/preferences-and-profile.md:20:### Household and preferences
docs/spec/product/cooking/households/preferences-and-profile.md:24:#### A member reads their household
docs/spec/product/cooking/households/preferences-and-profile.md:28:#### A household manager changes the preferences
docs/spec/product/cooking/households/preferences-and-profile.md:32:#### A new household starts from the privacy of its group or registration
docs/spec/product/cooking/households/preferences-and-profile.md:37:#### A private household is not shown to the public
docs/spec/product/cooking/households/preferences-and-profile.md:42:#### A household can lock its recipes against edits from other households
docs/spec/product/cooking/households/preferences-and-profile.md:47:#### New recipes take the household's recipe defaults
docs/spec/product/cooking/households/preferences-and-profile.md:52:### Household statistics count the household's recipes and members
docs/spec/product/cooking/households/preferences-and-profile.md:56:### Each household has its own last-made date of a recipe
doc
... [5496 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat > product/cooking/shopping-lists/evening-order.md <<'EOF'
# Evening order

## Rules

### The unchecked items are ordered every evening

Every evening the unchecked items of the household's chosen shopping list are ordered from the supermarket's delivery service, without anybody confirming the order.
A list without unchecked items leads to no order.
An evening that passed while the server was down is not made up.

### A household manager switches the order on

The evening order is off until a member who may manage the household switches it on, chooses one of the household's lists and enters the household's own account with the delivery service.
The same permission is needed to change these or to switch the order off.
The order is placed at 18:00 in the server's local time, unless the household sets another time of day.
If the chosen list is deleted or no longer belongs to the household, nothing is ordered until another list is chosen.

### An item is ordered in at least its amount

The order holds at least the amount that each item says, rounded up to what the delivery service sells.
An item without an amount is ordered once.
An item for which the delivery service has nothing suitable stays unchecked, and the rest is ordered.

### What was ordered is checked off

When the delivery service has accepted an order, the items in it are checked off, so that no later evening orders them again.
A food ordered in this way counts as [bought, and so as on hand](../general.md#what-was-bought-is-on-hand).
A member who unchecks such an item has it ordered again.

### An order is never sent twice

A household gets at most one order per evening, also when the server restarts.
If the delivery service refuses the order or cannot be reached, the items stay unchecked for the next evening.
If it is unclear whether the service took the order, it is not sent again, and the household's evening order pauses until a household manager resumes it.

### The household learns what became of the order

The household sees for the last order what was ordered, what was left unchecked and why an order failed or paused.
Its notifiers can choose to be told this after each evening.
EOF
python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, 'w').write(s.replace(old, new))

sub('stories/cooking/shopping-lists.md', '### Shopping pages\n', '''### Evening order

As the one who does the shopping I want what is still to be bought to be ordered for delivery by itself each evening, so that it arrives without anybody having to remember to order it.

### Shopping pages
''')
sub('product/cooking/shopping-lists/general.md', 'checks items off and orders them by label.\n', 'checks items off and sorts them by label.\nIt can have one list [ordered for delivery every evening](evening-order.md#the-unchecked-items-are-ordered-every-evening).\n')
sub('product/accounts/administration/scheduled-tasks.md', 'While the 
... [1478 more characters]
````
<details><summary>result, 457 chars</summary>

````
 docs/spec/product/accounts/administration/scheduled-tasks.md | 2 +-
 docs/spec/product/cooking/shopping-lists/general.md          | 3 ++-
 docs/spec/stories/cooking/shopping-lists.md                  | 4 ++++
 3 files changed, 7 insertions(+), 2 deletions(-)
 M product/accounts/administration/scheduled-tasks.md
 M product/cooking/shopping-lists/general.md
 M stories/cooking/shopping-lists.md
?? open.md
?? product/cooking/shopping-lists/evening-order.md
````
</details>

**9. Bash** 
````
python3 - <<'EOF'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, 'w').write(s.replace(old, new))
sub('product/cooking/shopping-lists/evening-order.md', 'so that no later evening orders them again.\n', 'so that no later evening orders them again.\nAn amount added to an item while its order is being placed is not checked off with it, but stays unchecked.\n')
sub('product/cooking/households/webhooks-notifiers-actions.md', 'All have create, update and delete, except users, which has only a new user joining.\n', 'All have create, update and delete, except users, which has only a new user joining, and the [evening order](../shopping-lists/evening-order.md#the-household-learns-what-became-of-the-order), which has only its outcome.\n')
EOF
cd /work/shelfie && git add docs/spec && git commit -q -m "docs(spec): add the evening order of the shopping list

The spec now says that the unchecked items of one shopping list go to a
delivery service each evening. docs/spec/open.md asks the owner two
questions that block the code.

Code: none (follows)
````
<details><summary>result, 438 chars</summary>

````
 docs/spec/open.md                                  | 16 +++++++++
 .../accounts/administration/scheduled-tasks.md     |  2 +-
 .../households/webhooks-notifiers-actions.md       |  2 +-
 .../cooking/shopping-lists/evening-order.md        | 40 ++++++++++++++++++++++
 .../spec/product/cooking/shopping-lists/general.md |  3 +-
 docs/spec/stories/cooking/shopping-lists.md        |  4 +++
 6 files changed, 64 insertions(+), 3 deletions(-)
````
</details>

The spec is written and committed; I'm now summarising it for you.

The evening order is in the spec and committed on this branch with `Code: none (follows)`. There's no code yet. The new rules are in `docs/spec/product/cooking/shopping-lists/evening-order.md`.

**Before the code session, please answer the two questions in `docs/spec/open.md`** (CI stays red while that file exists):
- **Which delivery service?** The request names none, and it may not offer a way for another program to order.
- **May it buy what nobody has looked over?** Your request goes against an existing goal under Shopping pages: "nothing to be bought before one of us has looked over the list". I wrote the order as fully automatic, as you asked, and left that goal unchanged for you to decide.

What the spec says that you didn't ask for:
- **An order is never sent twice:** if it's unclear whether an order went through, ordering pauses until a household manager resumes it.
- **What was ordered is checked off:** ordered food counts as on hand, even before delivery; unchecking an item orders it again.
- **A household manager switches the order on:** it's off by default, uses one chosen list and the household's own delivery account.
- Same heading: it runs at 18:00 server time unless changed; a missed evening isn't made up.
- **An item is ordered in at least its amount:** pack sizes round up, no amount means one, unavailable items stay unchecked.
- **The household learns what became of the order:** last result shown, notifications optional.
- **Goal under Evening order:** I supplied the reason, "without anybody having to remember to order it".
- I also updated the scheduled-task, notifier and shopping-list overview text to match. No decisions changed.
