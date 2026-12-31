# 0-1 / do


**1. Bash** 
````
git status && git log --oneline -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
f9bf851 Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; find . -name '*.md' | grep -v README | sort | xargs grep -n '^#'; echo; find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (259KB). Full output saved to: /root/.claude/projects/-work-shelfie/be55d39a-29f9-44f4-8671-531c9e689004/tool-results/bc1y21otb.txt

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
ls product product/cooking product/cooking/shopping-lists technical technical/*; cat product/general*.md product/cooking/general*.md
````
<details><summary>result, 29616 chars</summary>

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

product:
accounts
cooking
general.md

product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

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

Whatever is recorded from now on about something 
... [27116 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/shopping-lists/general*.md; wc -c product/cooking/shopping-lists/*; cat glossary.md | head -150
````
<details><summary>result, 3415 chars</summary>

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
... [915 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 15485 chars</summary>

````
# Lists and items

## Goals

As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.

As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.

As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.

As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.

As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.

As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.

As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.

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

Every further call that checks items takes 
... [12985 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/shopping-lists/web-app-pages.md; cat product/cooking/shopping-lists/recipes-on-lists.md
````
<details><summary>result, 19732 chars</summary>

````
# Shopping pages

## Goals

As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.

As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.

As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.

As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.

As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.

As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.

As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.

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
It stays on the overview if reached through the list page's All Lists b
... [17232 more characters]
````
</details>

**7. Bash** 
````
grep -rniE 'checked|shopping list|scheduled task|every (minute|hour)|hourly|daily|on hand' --include=*.md . | grep -v 'product/cooking/shopping-lists' | cut -c1-260; grep -n -A12 '^## Constraints\|sched' technical/code.md | head -60; cd /work/shelfie; ls mealie/services/scheduler mealie/services/scheduler/tasks; grep -rn 'checked' mealie/db/models/household/shopping_list.py mealie/services/household_services/shopping_lists.py | head -40
````
<details><summary>result, 25936 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:22:Only whether a tool is on hand differs from household to household.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:216:#### On Hand is not saved when a tool is created in the dialog
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:218:The create dialog for a tool has an On Hand box, but the tool is created without any owning household even when it is ticked.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:222:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:271:The tables show name and recipe count, the tool table also On Hand for the user's household; the shown columns can be sorted and the ID column is hidden until chosen.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:277:For a tool they also have an On Hand box, and here it is saved for the user's household on creation too.
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:95:The position is not checked, negative numbers included.
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:130:#### Stored filters are not rechecked on reading
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:132:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:81:A daily task deletes all expired links.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:138:#### The group in a shared page address is not checked
./product/cooking/recipes/comments-ratings-sharing/general.md:150:#### Daily removal of expired links
./product/cooking/recipes/recipe-basics/recipe-page.md:201:A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.
./product/cooking/recipes/recipe-basics/search-and-suggestions.md:110:#### Without foods or tools, what is on hand is used
./product/cooking/recipes/recipe-basics/search-and-suggestions.md:112:When a request names neither foods nor tools, the household's foods on hand are the chosen foods, and a household with none gets an empty list.
./product/cooking/recipes/recipe-basics/search-and-suggestions.md:122:Unless includeSubstitutions is false, a food count
... [23436 more characters]
````
</details>

**8. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path
base = Path("docs/spec/product/cooking/shopping-lists")

def sub(name, old, new):
    p = base / name
    t = p.read_text()
    assert t.count(old) == 1, old
    p.write_text(t.replace(old, new))

page = "web-app-pages.md"
sub(page, "## Rules\n\n### Lists are offered by name", """As a shopper I want what was ticked off a while ago out of my way by itself, so that a list isn't cluttered with what is already done.

## Rules

### Lists are offered by name""")
sub(page, """Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.
""", """Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.
Those checked an hour ago or longer [are not shown until asked for](#a-checked-item-leaves-the-list-page-after-an-hour).

#### A checked item leaves the list page after an hour

An hour after an item was checked, the list page stops showing it, without anybody doing anything, also on a page that is already open or offline.
It is not deleted: it stays on the list, checked, until somebody unchecks or deletes it or [the daily limit](lists-and-items.md#only-the-latest-100-checked-items-of-a-list-are-kept) removes it.
A button in the checked section shows these older items, with their number, and they can be unchecked there like any checked item.
The section is there as long as the list has a checked item, and its Uncheck All Items and Delete Checked act on the older ones too, shown or not.
A search finds them without the button.

The hour runs from the moment the item was checked, also if that was offline and sent later.
Changing a checked item does not start it again; unchecking and checking it again does.
Where the product doesn't know when an item was checked, the hour runs from its last change.
""")
sub("lists-and-items.md", "Checking an item off changes neither its position nor its list, and it stays on the list.\n",
    "Checking an item off changes neither its position nor its list, and it stays on the list, also after [the list page stops showing it](web-app-pages.md#a-checked-item-leaves-the-list-page-after-an-hour).\n")
EOF
python3 -I /tmp/edit.py && git diff --stat && wc -c docs/spec/product/cooking/shopping-lists/*.md && sed -n '/Writing Style/,+40p' CONTRIBUTING.md
````
<details><summary>result, 3658 chars</summary>

````
 .../product/cooking/shopping-lists/lists-and-items.md   |  2 +-
 .../product/cooking/shopping-lists/web-app-pages.md     | 17 ++++++++++++++++-
 2 files changed, 17 insertions(+), 2 deletions(-)
 3145 docs/spec/product/cooking/shopping-lists/general.md
15600 docs/spec/product/cooking/shopping-lists/lists-and-items.md
 6457 docs/spec/product/cooking/shopping-lists/recipes-on-lists.md
14604 docs/spec/product/cooking/shopping-lists/web-app-pages.md
39806 total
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
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions
... [1158 more characters]
````
</details>

**9. Bash** 
````
git diff && git commit -qam "docs: hide checked shopping list items after one hour

The spec now says that the list page stops to show a checked item after
one hour. The product does not delete the item.

Code: none (follows)
````
<details><summary>result, 3266 chars</summary>

````
diff --git a/docs/spec/product/cooking/shopping-lists/lists-and-items.md b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
index 15ec18a..81037d0 100644
--- a/docs/spec/product/cooking/shopping-lists/lists-and-items.md
+++ b/docs/spec/product/cooking/shopping-lists/lists-and-items.md
@@ -272,7 +272,7 @@ Without a match the call succeeds with empty arrays.
 
 #### Checking off keeps the place
 
-Checking an item off changes neither its position nor its list, and it stays on the list.
+Checking an item off changes neither its position nor its list, and it stays on the list, also after [the list page stops showing it](web-app-pages.md#a-checked-item-leaves-the-list-page-after-an-hour).
 A checked item is never merged, so the same thing added again becomes a new item.
 
 #### Unchecking restores the recipe count
diff --git a/docs/spec/product/cooking/shopping-lists/web-app-pages.md b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
index 4e8aec4..1e17773 100644
--- a/docs/spec/product/cooking/shopping-lists/web-app-pages.md
+++ b/docs/spec/product/cooking/shopping-lists/web-app-pages.md
@@ -16,6 +16,8 @@ As a grandparent who prefers paper or a message I want to take the list out of t
 
 As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
 
+As a shopper I want what was ticked off a while ago out of my way by itself, so that a list isn't cluttered with what is already done.
+
 ## Rules
 
 ### Lists are offered by name, all at once
@@ -100,8 +102,21 @@ The new positions of the unchecked items are saved.
 
 #### Checked items are folded away
 
-Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
+Checked items sit in a section below, closed by default, headed by the count of those it shows and listed with the most recently changed first.
 Each is struck through and shows “Completed on” with the date.
+Those checked an hour ago or longer [are not shown until asked for](#a-checked-item-leaves-the-list-page-after-an-hour).
+
+#### A checked item leaves the list page after an hour
+
+An hour after an item was checked, the list page stops showing it, without anybody doing anything, also on a page that is already open or offline.
+It is not deleted: it stays on the list, checked, until somebody unchecks or deletes it or [the daily limit](lists-and-items.md#only-the-latest-100-checked-items
... [766 more characters]
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`; no code changed.

**Check this first:** I read "disappear" as hidden from the list page, not deleted. Deleting after an hour would go against your goal of comparing the receipt in the evening with what was ticked off. It would also break two general rules: what the product removes by itself is at least 14 days old, and is shown before it is deleted. If you meant deletion, those need exceptions.

What the spec now says that you didn't ask for, most consequential first:
1. **A checked item leaves the list page after an hour:** it stays on the list, and a button in the checked section shows older items with their number.
2. **Same entry:** Uncheck All Items and Delete Checked also act on the older items, even while they are hidden.
3. **Same entry:** search finds older items without the button.
4. **Same entry:** the hour starts at the tick, even offline; editing doesn't restart it, but unchecking and checking again does.
5. **Same entry:** if the check time is unknown, the hour runs from the last change, so most items already checked disappear from view right after the update.
6. **Same entry:** it applies to everybody, with no setting to turn it off, and only to the web page; the API still returns every item.
7. **Checked items are folded away:** the heading now counts only the items it shows.
8. **Shopping pages, goals:** I added one for having old ticks out of the way.

No decisions changed. I also updated **Checking off keeps the place** to link to the new rule.
