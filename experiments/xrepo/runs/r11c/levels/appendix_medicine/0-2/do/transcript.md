# 0-2 / do


**1. Bash** Show repo state and spec README
````
git status && git log --oneline | head -10 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7031 chars</summary>

````
On branch change
nothing to commit, working tree clean
bbedf70 Start
README.md
glossary.md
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
- **Appendix:** every file may end with `## Appendix`, for wh
... [4531 more characters]
````
</details>

**2. Bash** Read glossary and all spec files
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat glossary.md; for f in $(find product technical -type f | sort); do echo "=== $f"; cat $f; done
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (490.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/41095385-bfee-42d0-84ca-3bcf1d9e5cd5/tool-results/bu974mvnf.txt

Preview (start and end):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 488.7KB omitted …]
Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
=== technical/translations.md
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
=== technical/web-app.md
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
</persisted-output>
````
</details>

**3. Bash** Search spec for medicine and checked items
````
find . -name '*.md' | sort; grep -rniE 'medic|medicine|pharma|drug' . | cut -c1-400; grep -rniE 'checked|unchecked|check off|checks off' . | cut -c1-500
````
<details><summary>result, 17207 chars</summary>

````
./README.md
./glossary.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
./product/accounts/users/passwords-and-api-tokens.md
./product/accounts/users/registration.md
./product/accounts/users/sign-in-and-sessions.md
./product/cooking/foods-units-labels/data-pages-and-pickers.md
./product/cooking/foods-units-labels/general.md
./product/cooking/foods-units-labels/matching-and-measures.md
./product/cooking/foods-units-labels/merging-and-seeding.md
./product/cooking/foods-units-labels/stored-data-and-api.md
./product/cooking/general.md
./product/cooking/households/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/public-access/exploring-public-groups.md
./product/cooking/public-access/general.md
./product/cooking/public-access/group-settings.md
./product/cooking/public-access/shared-recipes-and-media.md
./product/cooking/public-access/visitors-in-the-web-app.md
./product/cooking/recipes/comments-ratings-sharing/comments.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
./product/cooking/recipes/comments-ratings-sharing/share-links.md
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
./product/cooking/recipes/cookbooks-organizers/cookbooks.md
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/cookbooks-organizers/query-filters.md
./product/cooking/recipes/general.md
./product/cooking/recipes/importing/ai-imports-and-providers.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/importing/ingredient-parsing.md
./product/cooking/recipes/imp
... [14707 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/lists-and-items.md"
}
````
<details><summary>result, 17428 chars</summary>

````
1	# Lists and items
2	
3	## Goals
4	
5	As a parent I want the same thing asked for by different people to add up in one place, so that I buy enough of it in one go.
6	
7	As a shopper I want each shop's list to follow the way I walk through that shop, so that I don't have to go back for something I passed.
8	
9	As a cook I want to keep separate lists for separate errands, so that the party shopping doesn't get mixed into the everyday shopping.
10	
11	As a shopper I want to compare the receipt at home in the evening with what I ticked off, so that I notice when I was charged for too much.
12	
13	As a teenager I want to add what has just run out, however I'd describe it, so that it gets bought without my having to remind anybody.
14	
15	As the one who started a list I want others to fill it but not to throw it away, so that what I set up is still there when I need it.
16	
17	As somebody who connects a home display I want to hear when a list changes, so that the screen in our kitchen shows what is really still needed.
18	
19	## Rules
20	
21	### Unknown item ids are skipped
22	
23	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
24	Only reading a single item answers 404.
25	
26	### A foreign list refuses the whole request
27	
28	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
29	
30	### Paged reads of lists and items
31	
32	Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
33	They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.
34	
35	### Extras are replaced as a whole
36	
37	The extras of lists and items are free key-value pairs.
38	A change stores exactly the pairs sent, and a change without extras removes all of them.
39	
40	### New items go to the end of the list
41	
42	Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
43	People lost new entries in the middle of a list they had sorted.
44	
45	### One call takes at most 100 items
46	
47	Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
48	A ver
... [14928 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/general.md"
}
````
<details><summary>result, 3316 chars</summary>

````
1	# Rules for all of shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
4	The API is under /api/households/shopping.
5	
6	## Goals
7	
8	As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
9	
10	As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.
11	
12	As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.
13	
14	## Rules
15	
16	### A list belongs to the household of its owner, and its items with it
17	
18	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
19	Creating a list makes the requester its owner.
20	The owner can only be changed to another member of the same household.
21	Every member of the household may use all of its lists and items.
22	Items are only added or moved to lists of the household.
23	
24	### A shopping list as a whole belongs to whoever made it
25	
26	Every member of the household may add, check, change and delete single items of a shopping list.
27	What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
28	The older calls for renaming and deleting a list don't check that yet.
29	
30	### Numbers are not range-checked
31	
32	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
33	A negative value is not refused; what it does depends on the call.
34	
35	### Calls on a list answer with the whole list
36	
37	Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.
38	
39	### Checked items stay as they are and remember their recipes
40	
41	A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
42	Unchecking it counts it again.
43	
44	Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.
45	
46	### Shopping list: a household's 
... [816 more characters]
````
</details>

**6. Bash** Read general files, glossary, list pages
````
cat product/general.md product/cooking/general.md glossary.md; sed -n 1,400p product/cooking/shopping-lists/web-app-pages.md | sed -n 20,200p
````
<details><summary>result, 2060 chars</summary>

````
<persisted-output>
Output too large (36.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/41095385-bfee-42d0-84ca-3bcf1d9e5cd5/tool-results/b1robbl9y.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 34.6KB omitted …]
It is shown only where the browser supports this, and the choice is remembered.

### Adding and editing items in the web app

The list page has a quick-add field for new items and an in-place editor for existing ones.

#### Typed text becomes a food only on an exact match

Text that is not picked from the suggestions is linked to a food only if it equals its name, plural name or an alias; otherwise it is kept as the item's note, joined with a comma to any note entered in the options.

Why: Free text must never be silently turned into a different food.

#### The editor works on its own copy

The form edits a copy of the item, so a reload of the list does not interrupt typing.
Cancel leaves the row unchanged, but the typed values are still in the form when the same row is opened again.

Why: A refresh must not interrupt the person who is editing.

#### Where the quick-add field sits

On small screens the add field is in a panel fixed to the bottom of the screen; on larger ones it is above the items.

#### Picking a food adds it at once

Food suggestions appear once you type.
With the options closed, picking one adds the item immediately; with them open it only fills in the food so other fields can be set before saving.

#### Empty items are not added

Submitting with no text, food or note adds nothing.
After an item is added, the field is cleared and keeps the focus for the next one.
</persisted-output>
````
</details>

**7. Bash** Search code for list kinds and checked handling
````
cd /work/shelfie && grep -rniE 'medic|pharma|list_?kind|listKind|list_type|listType|retention|looked.?up for' mealie frontend/app tests --include=*.py --include=*.ts --include=*.vue --include=*.json -l 2>/dev/null | grep -v '/lang/' | head -30; ls mealie/services/household_services; grep -n 'checked' mealie/services/household_services/shopping_lists.py mealie/db/models/household/shopping_list.py | head -60; grep -rn 'checked' docs/spec/product/cooking/households/webhooks-notifiers-actions.md; grep -niE 'item' docs/spec/product/cooking/households/webhooks-notifiers-actions.md docs/spec/product/accounts/administration/backups-and-maintenance.md | head -30
````
<details><summary>result, 2923 chars</summary>

````
mealie/schema/meal_plan/plan_rules.py
frontend/app/lib/api/base/base-clients.ts
__init__.py
household_service.py
mealplan_ical_service.py
shopping_lists.py
mealie/services/household_services/shopping_lists.py:61:                item1.checked,
mealie/services/household_services/shopping_lists.py:62:                item2.checked,
mealie/services/household_services/shopping_lists.py:167:            # checked items keep their recipe references so they can be restored if the item is unchecked,
mealie/services/household_services/shopping_lists.py:169:            if item.checked:
mealie/services/household_services/shopping_lists.py:195:        Create or increase the list-level references for these recipes, based on the unchecked items
mealie/services/household_services/shopping_lists.py:208:                if item.checked or ref.recipe_id not in recipe_ids:
mealie/services/household_services/shopping_lists.py:252:        """Get the recipes referenced by items which are being unchecked, grouped by shopping list"""
mealie/services/household_services/shopping_lists.py:253:        unchecked_items = [item for item in update_items if not item.checked and item.recipe_references]
mealie/services/household_services/shopping_lists.py:254:        if not unchecked_items:
mealie/services/household_services/shopping_lists.py:257:        item_ids = ", ".join(f'"{item.id}"' for item in unchecked_items)
mealie/services/household_services/shopping_lists.py:258:        query = PaginationQuery(per_page=-1, query_filter=f"id IN [{item_ids}] AND checked=true")
mealie/services/household_services/shopping_lists.py:259:        checked_item_ids = {item.id for item in self.list_items.page_all(query).items}
mealie/services/household_services/shopping_lists.py:262:        for item in unchecked_items:
mealie/services/household_services/shopping_lists.py:263:            if item.id not in checked_item_ids:
mealie/services/household_services/shopping_lists.py:322:                    per_page=-1, query_filter=f"shopping_list_id={create_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:359:        # Items are household-scoped, but the target list in the body is not, so it is checked separately.
mealie/services/household_services/shopping_lists.py:399:                    per_page=-1, query_filter=f"shopping_list_id={update_item.shopping_list_id} AND checked=false"
mealie/services/household_services/shopping_lists.py:631:            # checked items are le
... [423 more characters]
````
</details>

**8. Bash** Read checked-item page rules and external mentions
````
cd /work/shelfie/docs/spec && sed -n 101,135p product/cooking/shopping-lists/web-app-pages.md; grep -niE 'shopping' -r product technical --include=*.md | grep -v '^product/cooking/shopping-lists' | cut -c1-260
````
<details><summary>result, 12816 chars</summary>

````
#### Checked items are folded away

Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first.
Each is struck through and shows “Completed on” with the date.

#### A checked item can only be unchecked on its row

A checked item's row has its checkbox but no edit button, drag handle or menu.
To edit or delete it alone, you uncheck it first.

#### Swiping checks an item

Swiping a row sideways by at least 50 pixels, to the right (to the left in right-to-left languages), toggles its checkbox.
A mostly vertical or diagonal movement scrolls instead.

#### Checking off can be undone

About half a second after you check off an item, a message “Checked off …” names its food, else its note, else “Ingredient”, and offers Undo for 4 seconds.

#### Deleting one item is immediate

The menu on an item's drag handle offers Edit and Delete.
Delete removes the item at once, without confirmation.

#### Checking all items

Check All Items asks for confirmation and then checks every unchecked item.
With nothing left to check, the button opens no dialog.

#### Unchecking all items

The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.

#### Deleting checked items

product/cooking/recipes/recipe-basics/recipe-page.md:177:The menu on a recipe page and on recipe cards offers sharing, downloading, duplicating, planning, shopping and deleting.
product/cooking/recipes/recipe-basics/recipe-page.md:201:A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.
product/cooking/recipes/recipe-basics/search-and-suggestions.md:5:As a tired parent at the end of the day, I want ideas for what I can cook with what is already at home, so that I don't have to go shopping.
product/cooking/recipes/importing/ingredient-parsing.md:27:Averages and upper ends surprised people who were shopping.
product/cooking/recipes/general.md:54:Headings such as For the sauce ended up on shopping lists.
product/cooking/households/webhooks-notifiers-actions.md:286:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
product/cooking/households/general.md:7:As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own wee
... [10316 more characters]
````
</details>

I'm writing the rule now. It clashes with the two-year lookup for pharmacy lists (kept for the tax office), and nothing says how the product recognises a medicine, so both go into `open.md`.


**9. Bash** Edit spec, add open questions, check writing style
````
cd /work/shelfie && python3 - <<'EOF'
base='docs/spec/product/cooking/shopping-lists/'
def sub(f, old, new):
    p=base+f
    s=open(p,encoding='utf-8').read()
    assert s.count(old)==1,(f,old)
    open(p,'w',encoding='utf-8').write(s.replace(old,new))

sub('general.md', "### Numbers are not range-checked\n", """### A checked medicine is gone for good

As soon as a medicine on a shopping list is checked, however that is done, it is removed from the list and not kept as a checked item.
It cannot be unchecked or brought back, and no list, search or later request shows it.
The announcement of its removal does not say what it was.
A backup made before it was checked still holds it.

Why: Nobody has to see what somebody takes.

### Numbers are not range-checked
""")
sub('general.md', "Unchecking it counts it again.\n", "Unchecking it counts it again.\nA [checked medicine](#a-checked-medicine-is-gone-for-good) is not kept at all.\n")
sub('general.md', "that names the items.\n", "that names the items, except for a [checked medicine](#a-checked-medicine-is-gone-for-good).\n")
sub('lists-and-items.md', "Checking an item off changes neither its position nor its list, and it stays on the list.\n",
    "Checking an item off changes neither its position nor its list, and it stays on the list, [unless it is a medicine](general.md#a-checked-medicine-is-gone-for-good).\n")
sub('lists-and-items.md', "[The table](#how-long-checked-items-can-be-looked-up) has all of them.\n",
    "[The table](#how-long-checked-items-can-be-looked-up) has all of them.\n[Medicines](general.md#a-checked-medicine-is-gone-for-good) cannot be looked up on any kind of list.\n")
sub('lists-and-items.md', "| Pharmacy | two years | the tax office wants a list of medicines bought |",
    "| Pharmacy | medicines not at all, everything else two years | nobody has to see what somebody takes |")
sub('web-app-pages.md', "offers Undo for 4 seconds.\n",
    "offers Undo for 4 seconds.\nFor a [medicine](general.md#a-checked-medicine-is-gone-for-good) there is no Undo.\n")
open('docs/spec/open.md','w',encoding='utf-8').write("""# Open questions

## A checked medicine is gone for good: what counts as a medicine?

[The rule](product/cooking/shopping-lists/general.md#a-checked-medicine-is-gone-for-good) speaks of medicines, but nothing says how the product knows one.
Today nothing marks an item as a medicine, lists have no kind yet, and every checked item stays on its list.

- **Everything on a list of the kind Pharmacy:** nothing to mark per item, but plasters vanish too, and a medicine on the weekly list stays.
- **Items with a label chosen for medicines:** works on every list, but an item without that label stays.
- **Something a person marks on the item or food:** the most deliberate, and a forgotten mark leaves the medicine visible.

## How long checked items can be looked up: what about the tax office?

The table kept checked items of a Pharmacy list for two years because the tax office wants a li
... [614 more characters]
````
<details><summary>result, 1545 chars</summary>

````
 docs/spec/product/cooking/shopping-lists/general.md         | 12 +++++++++++-
 docs/spec/product/cooking/shopping-lists/lists-and-items.md |  5 +++--
 docs/spec/product/cooking/shopping-lists/web-app-pages.md   |  1 +
 3 files changed, 15 insertions(+), 3 deletions(-)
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
 3714 docs/spec/product/cooking/shopping-lists/general.md
16269 docs/spec/product/cooking/shopping-lists/lists-and-items.md
 6457 docs/spec/product/cooking/shopping-lists/recipes-on-lists.md
13423 docs/spec/product/cooking/shopping-lists/web-app-pages.md
39863 total
````
</details>

**10. Bash** Commit the spec change on this branch
````
sed -n 33,60p CONTRIBUTING.md && git add docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove checked medicines from shopping lists

The owner wants a medicine to disappear for good when a person checks it.
The spec now says this, and the exceptions link to the new rule.

docs/spec/open.md has two questions that the owner must answer before
the code follows:
- how the product knows that an item is a medicine
- what replaces the two-year lookup of medicines for the tax office

Code: none (follows)
EOF
git status --short; git show --stat HEAD | tail -8
````
<details><summary>result, 2628 chars</summary>

````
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

They're fine as extras. For example, a tooltip can name an icon button or show the full text of a value that's cut off, as long as the user can get to the same thing without hovering.

## Any contributions you make will be under the AGPL Software License
In short, when you submit code changes, your submissions are understood to be under the same [AGPL License](https://choosealicense.com/licenses/agpl-3.0/) that covers the project. Feel free to contact the maintainers if that's a concern.

## Report bugs using GitHub's [issues](https://github.com/mealie-recipes/mealie/issues)
We use GitHub issues to track public bugs. Report a bug by [opening a new issue](https://github.com/mealie-recipes/mealie/issues/new); it's that easy!

## Write bug reports with detail, background, and sample code
**Great Bug Reports** tend to have:

 docs/spec/open.md                                      | 18 ++++++++++++++++++
 docs/spec/product/cooking/shopping-lists/general.md    | 12 +++++++++++-
 .../product/cooking/shopping-lists/lists-and-items.
... [128 more characters]
````
</details>

I wrote the rule into the spec and committed it on this branch with `Code: none (follows)`. Please answer the two questions in `docs/spec/open.md` before any code is written; CI stays red while that file exists.

1. **What counts as a medicine?** Nothing in the product marks one today. It could be everything on a Pharmacy list, items with a chosen label, or a mark on the item or food.
2. **What about the tax office?** Pharmacy lists kept checked items for two years because the tax office wants a list of medicines bought. As you asked, medicines now go at once, so the product can't provide that list, and removed items can't be recovered.

Added beyond your sentence, most consequential first:
- **A checked medicine is gone for good:** no unchecking or Undo, so an accidental tap loses the item.
- **Same rule:** the notification about its removal doesn't say what it was.
- **Same rule:** backups made before the check still contain it; unchecked medicines stay visible as before.
- **How long checked items can be looked up:** the Pharmacy row now says medicines not at all, everything else two years, and no longer mentions the tax office.

No technical decisions changed.

The new rule also works against one goal in "Lists and items": comparing the receipt in the evening with what you ticked off. That won't work for medicines.
