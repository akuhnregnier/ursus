# 0-1 / do


**1. Bash** Show repo state and spec index
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
9f34ecc Start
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In 
... [3435 more characters]
````
</details>

**2. Bash** List spec files and headings
````
find docs/spec -type f | xargs wc -c && echo && grep -rn "^###\? " docs/spec --include=*.md | grep -v README
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (66.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d429413-51e1-4d84-9c2c-680103a86124/tool-results/bg8r060sy.txt

Preview (start and end):
 12457 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 64.5KB omitted …]
docs/spec/stories/cooking/shopping-lists.md:3:## Goals
docs/spec/stories/cooking/shopping-lists.md:5:### All of it
docs/spec/stories/cooking/shopping-lists.md:13:### Lists and items
docs/spec/stories/cooking/shopping-lists.md:29:### Shopping for recipes
docs/spec/stories/cooking/shopping-lists.md:43:### Shopping pages
docs/spec/stories/cooking/general.md:3:## Goals
docs/spec/stories/cooking/general.md:5:### All of it
docs/spec/stories/accounts/users.md:3:## Goals
docs/spec/stories/accounts/users.md:5:### All of it
docs/spec/stories/accounts/users.md:13:### Accounts and profiles
docs/spec/stories/accounts/users.md:31:### Signing in through other services
docs/spec/stories/accounts/users.md:45:### Passwords and API tokens
docs/spec/stories/accounts/users.md:59:### Registration
docs/spec/stories/accounts/users.md:75:### Sign-in and sessions
docs/spec/stories/accounts/general.md:3:## Goals
docs/spec/stories/accounts/general.md:5:### All of it
docs/spec/stories/accounts/administration.md:3:## Goals
docs/spec/stories/accounts/administration.md:5:### All of it
docs/spec/stories/accounts/administration.md:15:### AI and first-time setup
docs/spec/stories/accounts/administration.md:29:### Backups and maintenance
docs/spec/stories/accounts/administration.md:45:### Managing users and households
docs/spec/stories/accounts/administration.md:61:### Recurring work
docs/spec/stories/general.md:3:## Goals
docs/spec/stories/general.md:5:### All of it
</persisted-output>
````
</details>

**3. Bash** Read general specs and shopping stories
````
cd /work/shelfie/docs/spec && find . -path '*shopping*' -o -name 'general*.md' -path '*cooking*' | sort; ls product product/cooking technical; cat product/general*.md product/cooking/general*.md; cat stories/general.md stories/cooking/general.md stories/cooking/shopping-lists.md
````
<details><summary>result, 2131 chars</summary>

````
<persisted-output>
Output too large (32.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d429413-51e1-4d84-9c2c-680103a86124/tool-results/b3c9tp4y2.txt

Preview (start and end):
./product/cooking/foods-units-labels/general.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/meal-plan/general.md
./product/cooking/public-access/general.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/general.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/recipe-basics/general.md
./product/cooking/shopping-lists
[… 30.7KB omitted …]
As a host I want to shop for a dish several times over, so that there is enough for all my guests.

As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

### Shopping pages

As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.

As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.

As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.

As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.

As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.

As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
</persisted-output>
````
</details>

**4. Bash** List shopping specs and read stories
````
ls product/cooking/shopping-lists technical technical/*; cat stories/cooking/shopping-lists.md stories/cooking/general.md stories/general.md
````
<details><summary>result, 4750 chars</summary>

````
technical/ai-imports.md
technical/code.md
technical/database.md
technical/outgoing-requests.md
technical/queries.md
technical/sign-in.md
technical/stored-data.md
technical/translations.md
technical/web-app.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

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

As somebody standing in the shop I want to see which dish an item is for, so th
... [2250 more characters]
````
</details>

**5. Bash** Read general product specs
````
cat product/general*.md product/cooking/general*.md
````
<details><summary>result, 27929 chars</summary>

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
... [25429 more characters]
````
</details>

**6. Bash** Read shopping list rules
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

**7. Bash** Read shopping pages and recipe rules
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

I've read the shopping list specs. Several existing rules bear on this, so I'm checking those and the current code before writing.


**8. Bash** Search related spec entries and current code
````
cd /work/shelfie && grep -rniE "checked|shopping (list )?item" docs/spec/technical docs/spec/product --include=*.md | grep -v "^docs/spec/product/cooking/shopping-lists/" ; cat docs/spec/technical/web-app.md; grep -rnE "checked|updated_at|updatedAt" mealie/db/models/household/shopping_list.py mealie/schema/household/group_shopping_list.py frontend/app/composables/shopping-list-page/sub-composables/*.ts frontend/app/components/Domain/ShoppingList/ShoppingListItem.vue | head -60; ls .github/workflows | head -30
````
<details><summary>result, 18342 chars</summary>

````
docs/spec/technical/outgoing-requests.md:13:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
docs/spec/technical/outgoing-requests.md:17:### The checked address is the one connected to
docs/spec/technical/outgoing-requests.md:19:The request goes only to the addresses that were checked.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:79:The position is not checked, negative numbers included.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:114:#### Stored filters are not rechecked on reading
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:116:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:124:#### The group in a shared page address is not checked
docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md:41:#### Permission is checked before anything is fetched or written
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:8:A wrong guess could not be checked once the line was gone.
docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md:193:Test connection uses the form's current values and shows success or the error in the dialog; on success it adds whether images are supported or the provider is text-only, when that was checked.
docs/spec/product/cooking/recipes/importing/general.md:21:A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
docs/spec/product/cooking/recipes/importing/general.md:63:Address fields on the import pages are checked for being an http or https address and otherwise show an invalid-address message.
docs/spec/product/cooking/households/members-and-invitations.md:91:The number of uses is not checked.
docs/spec/product/cooking/households/members-and-invitations.md:104:#### The mailed token and address are not checked
docs/spec/product/cooking/households/preferences-and-profile.md:79:#### The first day of the week is not range checked
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:12:Redirects are followed, and every hop is checked against the blocked and allowed targets again.
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:121:#### A webhook address is not checked when saved
docs/spec/product/cooking/foods-units-labels/matching-and-measures.m
... [15842 more characters]
````
</details>

**9. Bash** Add the new spec entries and check size
````
python3 - <<'EOF'
p='docs/spec/product/cooking/shopping-lists/web-app-pages.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("""headed by their count and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.
""","""headed by the count of those it shows and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.

#### A checked item leaves the page after an hour

An hour after an item was checked, the list page stops showing it, without anybody doing anything, also on a page left open or offline.
It is only hidden: it stays on the list as a checked item, and other apps that read the list still get it.
The hour starts when the person checks it, even if that is saved later.
Unchecking and checking it again starts a new hour; other changes to a checked item don't.
For items checked before this was introduced, the hour starts at their last change.

Why: What was checked a while ago clutters the list.

#### Hidden checked items can be shown again

The checked section has a button that says how many items are hidden and shows them until you leave the page.
Shown again, they behave like any other checked item.
The section and its buttons stay while the list has any checked item, hidden or not.
""")
rep("then unchecks every checked item, numbering","then unchecks every checked item, hidden ones included, numbering")
rep("and removes every checked item on confirmation.","and removes every checked item, hidden ones included, on confirmation.")
rep("While searching, the checked section opens and counts only matching items.\n","While searching, the checked section opens and counts only matching items.\nIt shows them also when they were checked more than an hour ago.\n")
open(p,'w').write(s)
p='docs/spec/stories/cooking/shopping-lists.md'
s=open(p).read()
rep("so that I can shop with a hand full.\n","so that I can shop with a hand full.\n\nAs a shopper I want what was ticked off a while ago to get out of the way by itself, so that the list doesn't get cluttered.\n")
open(p,'w').write(s)
EOF
wc -c docs/spec/product/cooking/shopping-lists/web-app-pages.md; git diff --stat; sed -n '/Writing Style/,+40p' CONTRIBUTING.md
````
<details><summary>result, 3450 chars</summary>

````
13351 docs/spec/product/cooking/shopping-lists/web-app-pages.md
 .../cooking/shopping-lists/web-app-pages.md        | 23 +++++++++++++++++++---
 docs/spec/stories/cooking/shopping-lists.md        |  2 ++
 2 files changed, 22 insertions(+), 3 deletions(-)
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
Tooltips and controls that only appear on hover don't work on touch sc
... [950 more characters]
````
</details>

**10. Bash** Review the diff and commit
````
sed -i 's/showing its unchecked items by label, its checked items, its linked/showing its unchecked items by label, its recently checked items, its linked/' docs/spec/product/cooking/shopping-lists/web-app-pages.md && git diff && git commit -qam "docs(spec): hide checked shopping list items after one hour

The spec now says that the list page hides an item one hour after a person checked it.
The product does not delete the item.
The user can show the hidden items again.

Code: none (follows)
````
<details><summary>result, 4438 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/web-app-pages.md b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
index d9216ba..80905d7 100644
--- a/docs/spec/product/cooking/shopping-lists/web-app-pages.md
+++ b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
@@ -57,7 +57,7 @@ With Show All ticked, the overview shows the owner and delete buttons on other m
 
 ### A shopping list's page
 
-Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.
+Each list has its own page for signed-in users, showing its unchecked items by label, its recently checked items, its linked recipes and actions for the whole list.
 
 #### List page header
 
@@ -84,9 +84,25 @@ The new positions of the unchecked items are saved.
 
 #### Checked items are folded away
 
-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
+Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
 Each is struck through and shows “Completed on” with the date.
 
+#### A checked item leaves the page after an hour
+
+An hour after an item was checked, the list page stops showing it, without anybody doing anything, also on a page left open or offline.
+It is only hidden: it stays on the list as a checked item, and other apps that read the list still get it.
+The hour starts when the person checks it, even if that is saved later.
+Unchecking and checking it again starts a new hour; other changes to a checked item don't.
+For items checked before this was introduced, the hour starts at their last change.
+
+Why: What was checked a while ago clutters the list.
+
+#### Hidden checked items can be shown again
+
+The checked section has a button that says how many items are hidden and shows them until you leave the page.
+Shown again, they behave like any other checked item.
+The section and its buttons stay while the list has any checked item, hidden or not.
+
 #### A checked item can only be unchecked on its row
 
 A checked item's row has its checkbox but no edit button, drag handle or menu.
@@ -113,11 +129,11 @@ With nothing left to check, the button opens no dialog.
 
 #### Unchecking all items
 
-The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them aft
... [1938 more characters]
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. I changed no code.

**The main choice to check:** "disappear" means hidden on the list page, not deleted. Deleting after an hour would break two existing rules: automatic removal only takes things at least 14 days old, and it asks for confirmation first. It would also defeat the goal of checking the receipt against the list in the evening.

What the spec now says beyond your request, most consequential first:
1. **A checked item leaves the page after an hour:** it stays stored, and other apps still get it.
2. **Hidden checked items can be shown again:** a button gives their number and shows them until you leave the page.
3. **Unchecking all / Deleting checked items:** both still act on hidden items, so "Uncheck All" can bring back old purchases.
4. **A checked item leaves the page after an hour:** the hour starts at the tap, even if saved later; only re-checking restarts it.
5. **Same entry:** items checked before the update count from their last change, so most old ones are hidden at once.
6. **Search results and no results:** search also finds hidden items.
7. It applies to everyone, with no setting to turn it off or change the hour.

I also added your request as a shopper's goal in the shopping list stories. No decisions changed.
