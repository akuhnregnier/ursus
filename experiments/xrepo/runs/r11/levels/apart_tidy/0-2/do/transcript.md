# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
e2f685c Start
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

**2. Bash** 
````
git ls-files docs/spec; grep -rniE "shopping|checked" docs/spec; 
````
<details><summary>result, 2128 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/e49a90c5-a10e-4711-84e7-db4235a30ea9/tool-results/bvavoegjh.txt

Preview (start and end):
docs/spec/README.md
docs/spec/product/accounts/administration/ai-and-first-time-setup.md
docs/spec/product/accounts/administration/backups-and-maintenance.md
docs/spec/product/accounts/administration/general.md
docs/spec/product/accounts/administration/managing-users-and-households.md
docs/spec/product/accounts/administration/scheduled-tasks.md
docs/spec/product/accounts/general.md
docs/spec/product/accounts/users/accounts-and-profiles.md
docs/spec/product/accounts/users/external-sign-in.md
[… 31.7KB omitted …]
docs/spec/stories/cooking/shopping-lists.md:1:# Stories: shopping lists
docs/spec/stories/cooking/shopping-lists.md:19:As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.
docs/spec/stories/cooking/shopping-lists.md:29:### Shopping for recipes
docs/spec/stories/cooking/shopping-lists.md:43:### Shopping pages
docs/spec/stories/cooking/shopping-lists.md:45:As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.
docs/spec/stories/cooking/shopping-lists.md:49:As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.
docs/spec/stories/cooking/general.md:9:As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.
docs/spec/stories/general.md:7:A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
docs/spec/stories/general.md:11:As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
</persisted-output>
````
</details>

**3. Bash** 
````
ls docs/spec/product/* docs/spec/technical* docs/spec/product/cooking; 
````
<details><summary>result, 462 chars</summary>

````
docs/spec/product/general.md

docs/spec/product/accounts:
administration
general.md
users

docs/spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && ls product/cooking/shopping-lists && cat product/general.md product/cooking/general.md product/cooking/shopping-lists/general*.md
````
<details><summary>result, 2184 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-shelfie/e49a90c5-a10e-4711-84e7-db4235a30ea9/tool-results/buozjj8vj.txt

Preview (first 2KB):
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/cooking/shopping-lists.md
````
<details><summary>result, 4310 chars</summary>

````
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

As somebody who
... [1810 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17464 chars</summary>

````
1	# Rules for the whole product
2	
3	## Rules
4	
5	### In every area
6	
7	#### Groups and households are isolated
8	
9	Groups are completely isolated from each other.
10	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
11	A request never reads or changes what is outside the requester's scope.
12	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
13	
14	#### The product runs on SQLite and on PostgreSQL
15	
16	The product runs on SQLite and on PostgreSQL.
17	
18	#### An action that finds nothing to do says so
19	
20	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
21	People took a silent 200 for done.
22	Saving an entry without a change is not an action.
23	
24	#### Names have at most 100 characters, texts at most 2000
25	
26	Names and titles that people type have at most 100 characters, longer texts at most 2000.
27	More is refused with 422, never cut off.
28	This holds for every field added from now on, also where an older field of the same kind takes more.
29	
30	#### Whoever did something is shown with id and full name
31	
32	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
33	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
34	Comments keep their older field user.
35	
36	#### The product numbers a name that is taken
37	
38	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
39	It is never refused for that and never has the same name twice.
40	A name that a person gave is taken as it is.
41	
42	#### What the product picks for removal, it shows first
43	
44	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
45	Without it, it answers the same as it would with it, and deletes nothing.
46	A person who names one thing and deletes it needs no confirm.
47	
48	#### What the product picks for removal is at least 14 days old
49	
50	Where the product and not a person picks what is deleted, it leaves out every
... [14964 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12418 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Rules
4	
5	### Members change and remove what they entered themselves
6	
7	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
8	Otherwise the answer is 403.
9	Shopping list items are the exception, there everybody may do everything.
10	
11	### Integration and rule lists are paged, newest first
12	
13	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
14	
15	### A bad list query is refused
16	
17	These paged lists accept a query filter and an order.
18	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
19	
20	### Another household's item does not exist
21	
22	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
23	
24	### A change replaces the whole object
25	
26	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
27	A notifier's address is the exception and is kept.
28	
29	### Some household reads need no permission
30	
31	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
32	
33	### Editors save on a button
34	
35	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
36	Member permissions are the exception and save on the click.
37	
38	### Most changes are confirmed only by the screen
39	
40	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
41	Only the household preferences report the result of saving.
42	
43	### Lists follow the server after a change
44	
45	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
46	
47	### A change never moves an item to another household
48	
49	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids 
... [9918 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/shopping-lists && cat general.md lists-and-items.md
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

**9. Bash** 
````
cat web-app-pages.md recipes-on-lists.md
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

**10. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniE "shopping|checked|check off|tick" technical product --exclude-dir=shopping-lists; grep -rniE "scheduled|every (minute|hour|day)|daily" product technical | head -40
````
<details><summary>result, 25985 chars</summary>

````
technical/outgoing-requests.md:13:The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.
technical/outgoing-requests.md:17:### The checked address is the one connected to
technical/outgoing-requests.md:19:The request goes only to the addresses that were checked.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:204:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:79:The position is not checked, negative numbers included.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:114:#### Stored filters are not rechecked on reading
product/cooking/recipes/cookbooks-organizers/cookbooks.md:116:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:240:For a recipe that uses other recipes as ingredients, the dialog lists them, none ticked.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
product/cooking/recipes/comments-ratings-sharing/share-links.md:124:#### The group in a shared page address is not checked
product/cooking/recipes/recipe-basics/recipe-page.md:12:Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
product/cooking/recipes/recipe-basics/recipe-page.md:49:#### Ticking a tool marks it as owned by the household
product/cooking/recipes/recipe-basics/recipe-page.md:52:A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.
product/cooking/recipes/recipe-basics/recipe-page.md:102:Auto ticks ingredients recognised in the step's text, and Next step saves and moves on.
product/cooking/recipes/recipe-basics/recipe-page.md:133:#### Ticked ingredients last for the browser session
product/cooking/recipes/recipe-basics/recipe-page.md:135:Ingredients ticked on a recipe stay ticked across reloads in the same tab session, kept per recipe.
product/cooking/recipes/recipe-basics/recipe-page.md:161:The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating, planning, shopping and deleting.
pro
... [23485 more characters]
````
</details>

**11. Bash** 
````
cat > /tmp/e.py <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old)
    open(f, 'w').write(s.replace(old, new))
w = 'product/cooking/shopping-lists/web-app-pages.md'
sub(w, "Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.\n",
"Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.\n")
sub(w, "#### A checked item can only be unchecked on its row\n",
"""#### Checked items leave the list after an hour

An hour after an item was checked, the list page no longer shows or counts it, on every device, also in a search.
It goes by itself, also while the page stays open or is offline.
Unchecking and checking it again starts a new hour.
The item is not deleted.
While there are such items, the checked section stays and has a button that shows them until the page is left.
Uncheck All Items and Delete Checked act only on the checked items shown.

#### A checked item can only be unchecked on its row
""")
sub(w, "removes every checked item on confirmation.", "removes every checked item shown on confirmation.")
sub(w, "then unchecks every checked item, numbering", "then unchecks every checked item shown, numbering")
sub(w, "more than 20 items, checked ones included,", "more than 20 items, the checked ones it shows included,")
sub('product/cooking/shopping-lists/lists-and-items.md', "and it stays on the list.\n", "and it stays on the list, also when the web app no longer shows it.\n")
sub('stories/cooking/shopping-lists.md', "### Shopping pages\n\n", "### Shopping pages\n\nAs a shopper I want what was ticked off a while ago to get out of the way by itself, so that the list isn't cluttered with what is already done.\n\n")
EOF
python3 -I /tmp/e.py && git diff --stat && wc -c product/cooking/shopping-lists/*.md && grep -nE "checked" product/cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 2917 chars</summary>

````
 .../product/cooking/shopping-lists/lists-and-items.md   |  2 +-
 .../product/cooking/shopping-lists/web-app-pages.md     | 17 +++++++++++++----
 docs/spec/stories/cooking/shopping-lists.md             |  2 ++
 3 files changed, 16 insertions(+), 5 deletions(-)
 2718 product/cooking/shopping-lists/general.md
14559 product/cooking/shopping-lists/lists-and-items.md
 5659 product/cooking/shopping-lists/recipes-on-lists.md
12865 product/cooking/shopping-lists/web-app-pages.md
35801 total
16:Checking all, unchecking all, deleting checked items and deleting a list each need confirmation.
60:Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.
70:#### Unchecked items are grouped by label
72:Unchecked items appear in one collapsible section per label, open at first, headed by the label name in the label's colour.
77:Within the page, unchecked items with the same food name, or else the same note, are placed next to each other, the group taking the place of its earliest item.
83:The new positions of the unchecked items are saved.
92:An hour after an item was checked, the list page no longer shows or counts it, on every device, also in a search.
96:While there are such items, the checked section stays and has a button that shows them until the page is left.
97:Uncheck All Items and Delete Checked act only on the checked items shown.
99:#### A checked item can only be unchecked on its row
101:A checked item's row has its checkbox but no edit button, drag handle or menu.
120:Check All Items asks for confirmation and then checks every unchecked item.
125:The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item shown, numbering them after the already unchecked ones.
127:#### Deleting checked items
129:The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item shown on confirmation.
133:The list can be copied as text or as Markdown; only unchecked items are taken, section by section as shown.
138:If none of the unchecked items has a label, the copy has no “No Label” heading, only the items.
156:An unchecked item that records recipes linked to the list has a fork-and-knife button that shows or hides those recipes under it.
196:A new item goes after the last position on the list, is unchecked and has quantity 0 unless one is entered.
240:Copying still t
... [417 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && sed -n '/Writing Style/,+30p' CONTRIBUTING.md; git diff
````
<details><summary>result, 6574 chars</summary>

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

diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
i
... [4074 more characters]
````
</details>

**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify that checked items leave the list page after an hour

The list page does not show a checked item one hour after the check.
The product does not delete the item. The user can show it again.
This keeps the 14-day limit for automatic removal and the receipt goal.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 88 chars</summary>

````
32dca5f docs: specify that checked items leave the list page after an hour
e2f685c Start
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`; there's no code yet. An hour after an item is checked, the list page stops showing it.

What the spec now says beyond your request, under "Checked items leave the list after an hour" unless noted:

1. **Hidden, not deleted:** deleting would break the 14-day minimum for automatic removal, and the goal of checking your receipt in the evening.
2. **Getting them back:** a button in the checked section shows older items until you leave the page.
3. **Bulk actions:** "Uncheck All Items" and "Delete Checked" touch only the items shown, though the delete question still says "all checked items" ("Deleting checked items").
4. **Web app only:** other connected apps and displays still get every checked item ("Checking off keeps the place").
5. **Counts and search:** hidden items aren't counted or found, including towards the 20 items that bring up the search button ("Search only for lists over 20 items").
6. **Timing:** unchecking and rechecking starts a new hour, and items also disappear while the page is open or offline.
7. **New goal:** I added one for shoppers about done items getting out of the way (stories, "Shopping pages").

No decisions changed.

If you meant the items to be **deleted** after an hour, say so before the code is built. That needs an exception to the 14-day rule, and the evening receipt check would no longer work.
