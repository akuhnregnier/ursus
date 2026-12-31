# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls docs/spec && git status && git log --oneline | head
````
<details><summary>result, 7230 chars</summary>

````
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would under
... [4730 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; grep -rn -i -E "shopping|check" . --include=*.md | grep -v '^./README' 
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (44.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/4cde3cb8-7ae2-4233-a99b-f4103445fc13/tool-results/bnug91uiy.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
ls product/cooking/shopping-lists stories stories/* technical; cat product/cooking/shopping-lists/general*.md
````
<details><summary>result, 3183 chars</summary>

````
stories/general.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

stories:
accounts
cooking
general.md

stories/accounts:
administration.md
general.md
users.md

stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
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

A shopping list has an optional name, an owning user, items, the reci
... [683 more characters]
````
</details>

**4. Bash** 
````
cat product/general*.md product/cooking/general*.md; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

Eve
... [7540 more characters]
````
</details>

**5. Bash** 
````
cat product/general*.md | head -c 27000 | tail -c 19000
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

**6. Bash** 
````
cat product/cooking/general*.md product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 26129 chars</summary>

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
... [23629 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 12276 chars</summary>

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
... [9776 more characters]
````
</details>

**8. Bash** 
````
cat stories/cooking/shopping-lists.md stories/general.md stories/cooking/general.md; cat product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 10111 chars</summary>

````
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

As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.

### Shopping for recipes

As a cook I want to put everything a dish needs on the list in one step, so that I don't copy ingredients over and forget one.

As a shopper I want what we already have at home to be left off, so that I don't pay for a second jar of something.

As a host I want to shop for a dish several times over, so that there is enough for all my guests.

As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

### Shopping pages

As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.

As a shopper in a shop with bad reception I want to carry on ticki
... [7611 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rn -i -E "checked|check off|shopping" docs/spec/technical docs/spec/product --include=*.md | grep -v '/shopping-lists/' | cut -c1-220; grep -rn -E "checked" mealie/services/household_services/shopping_lists.py mealie/db/models/household/shopping_list.py mealie/schema/household/group_shopping_list.py | head -40; grep -rn -i -E "checked" frontend/app/composables/shopping-list-page | head -40
````
<details><summary>result, 23200 chars</summary>

````
docs/spec/technical/outgoing-requests.md:13:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
docs/spec/technical/outgoing-requests.md:17:### The checked address is the one connected to
docs/spec/technical/outgoing-requests.md:19:The request goes only to the addresses that were checked.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:79:The position is not checked, negative numbers included.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:114:#### Stored filters are not rechecked on reading
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:116:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:124:#### The group in a shared page address is not checked
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:161:The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating, planning, shopping and deleting.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:185:A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.
docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:41:#### Permission is checked before anything is fetched or written
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:8:A wrong guess could not be checked once the line was gone.
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:13:Averages and upper ends surprised people who were shopping.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:193:Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or 
docs/spec/product/cooking/recipes/importing/general.md:21:A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
docs/spec/product/cooking/recipes/importing/general.md:63:Address fields on the import pages are checked for being an http or https address and otherwise show an invalid-address message.
docs/spec/product/cooking/recipes/general.md:44:Headings such as For the sauce ended up on shopping lists.
docs/spec/product/cooking/households/members-and-invitations.md:91:The number of uses is not checked.
docs/spec/product/cooking/house
... [20700 more characters]
````
</details>

**10. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; cat > /tmp/edit.py <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, a
    open(p, "w").write(s.replace(a, b))

w = "docs/spec/product/cooking/shopping-lists/web-app-pages.md"
sub(w, "Each is struck through and shows “Completed on” with the date.\n",
"""Each is struck through and shows “Completed on” with the date.
Those checked an hour ago or more [are not shown](#a-checked-item-disappears-from-the-page-after-an-hour).

#### A checked item disappears from the page after an hour

An hour after an item was checked, the list's page no longer shows it, to anyone who may see the list.
This needs no reload and no action, and happens offline too.
The item is not deleted: it stays on the list as a checked item.
The checked section, its number and [search](#what-search-looks-at) leave it out, and without any other checked item the section is gone.
The hour starts when the check is saved, so a check made offline starts it when it reaches the server.
Changing an item that is already checked does not start the hour again; unchecking and checking it does.
An item that was checked before the product recorded when counts from its last change.
""")
sub(w, "The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item,",
"The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item it shows,")
sub(w, "removes every checked item on confirmation.",
"removes on confirmation every checked item that the section shows.\nThose [no longer shown](#a-checked-item-disappears-from-the-page-after-an-hour) stay.")
sub(w, "The search button appears only when the list has more than 20 items, checked ones included,",
"The search button appears only when the page has more than 20 items to show, checked ones included,")
sub(w, "its unit's name and abbreviation and its label's name, in checked and unchecked items.",
"its unit's name and abbreviation and its label's name, in the unchecked items and the checked ones the page shows.")

l = "docs/spec/product/cooking/shopping-lists/lists-and-items.md"
sub(l, "Checking an item off changes neither its position nor its list, and it stays on the list.\n",
"Checking an item off changes neither its position nor its list, and it stays on the list.\nThe web app's list page [stops showing it after an hour](web-app-pages.md#a-checked-item-disappears-from-the-page-after-an-hour).\n")

s = "docs/spec/stories/cooking/shopping-lists.md"
sub(s, "### Shopping pages\n\n", "### Shopping pages\n\nAs a shopper I want what was ticked off a while ago to get out of the way by itself, so that the list isn't cluttered with what is done.\n\n")
EOF
python3 -I /tmp/edit.py && git diff --stat
````
<details><summary>result, 2617 chars</summary>

````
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
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

 .../cooking/shopping-lists/lists-and-items.md        |  1 +
 .../product/cooking/shopping-lists/web-app-pages.md  | 20 ++++++++++++++++
... [117 more characters]
````
</details>

The spec edits are in place: hidden after an hour on the list page, not deleted. I'm checking the diff and then committing.


**11. Bash** 
````
git diff && git commit -qam "docs(spec): hide checked items from the list page after one hour

The list page does not show an item one hour after a person checked it.
The product does not delete the item.

Code: none (follows)
````
<details><summary>result, 4987 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
index c1063f2..fbb24d5 100644
--- a/docs/spec/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
@@ -257,6 +257,7 @@ Without a match the call succeeds with empty arrays.
 #### Checking off keeps the place
 
 Checking an item off changes neither its position nor its list, and it stays on the list.
+The web app's list page [stops showing it after an hour](web-app-pages.md#a-checked-item-disappears-from-the-page-after-an-hour).
 A checked item is never merged, so the same thing added again becomes a new item.
 
 #### Unchecking restores the recipe count
diff --git a/docs/spec/product/cooking/shopping-lists/web-app-pages.md b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
index d9216ba..8e92ed8 100644
--- a/docs/spec/product/cooking/shopping-lists/web-app-pages.md
+++ b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
@@ -86,6 +86,17 @@ The new positions of the unchecked items are saved.
 
 Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
 Each is struck through and shows “Completed on” with the date.
+Those checked an hour ago or more [are not shown](#a-checked-item-disappears-from-the-page-after-an-hour).
+
+#### A checked item disappears from the page after an hour
+
+An hour after an item was checked, the list's page no longer shows it, to anyone who may see the list.
+This needs no reload and no action, and happens offline too.
+The item is not deleted: it stays on the list as a checked item.
+The checked section, its number and [search](#what-search-looks-at) leave it out, and without any other checked item the section is gone.
+The hour starts when the check is saved, so a check made offline starts it when it reaches the server.
+Changing an item that is already checked does not start the hour again; unchecking and checking it does.
+An item that was checked before the product recorded when counts from its last change.
 
 #### A checked item can only be unchecked on its row
 
@@ -113,11 +124,12 @@ With nothing left to check, the button opens no dialog.
 
 #### Unchecking all items
 
-The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.
+The checked section's 
... [2487 more characters]
````
</details>

I wrote the feature into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

The new rule is "A checked item disappears from the page after an hour". I read "disappear" as **hidden, not deleted**, because your general rules don't let the product delete recent items on its own.

**It goes against one of your goals:** the shopper who compares the receipt in the evening with what they ticked off. An item ticked off at 17:00 is gone from the page by 18:00, and the spec gives no way to show it again in the web app. If that matters, a "show older checked items" control would solve it.

Added beyond your request, for you to check:
1. **Delete Checked and Uncheck All** ("Deleting checked items", "Unchecking all items"): they act only on the checked items still shown.
2. **No way back** ("A checked item disappears…"): after an hour you can't untick the item in the web app. Adding it again makes a new item.
3. **Scope** (same entry): only the web list page hides items. The API still returns them.
4. **Start of the hour** (same entry): it starts when the check is saved, so an offline check counts from when it reaches the server.
5. **Existing items** (same entry): old checked items count from their last change, so most will vanish right after the update.
6. **Search** ("What search looks at", "Search only for lists over 20 items"): hidden items are not searched or counted towards the 20.
7. **New goal** ("Shopping pages"): I added one saying that ticked-off items should get out of the way by themselves.

No decisions changed.
