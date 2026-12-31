# 0-2 / do


**1. Bash** 
````
git status && git log --oneline -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
9fc5739 Start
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
find docs/spec -type f | xargs wc -c; for f in $(find docs/spec/product docs/spec/technical docs/spec -name '*.md' -not -name README.md | sort -u); do echo "=== $f"; cat $f; done; ls; ls .github/workflows; 
````
<details><summary>result, 2201 chars</summary>

````
<persisted-output>
Output too large (490.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/41ae104c-277a-44de-8653-c388e816db53/tool-results/bboftrac9.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 488.4KB omitted …]
=== docs/spec/technical/web-app.md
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
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
ci
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mise.toml
pyproject.toml
renovate.json
tests
uv.lock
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
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -name '*.md' | sort; echo; cat glossary.md; cat product/general*.md technical/general*.md; grep -rniE 'shopping|supermarket|deliver|order.*(online|shop)|schedul|nightly|every (day|night|evening)|daily|third.party|external|integration|webhook|timezone|time zone' --include=*.md . | grep -E '^[^:]+:#|Goals|As ' 
````
<details><summary>result, 22564 chars</summary>

````
./README.md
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
./product/cooking/recipes/importing/migrati
... [20064 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/general.md product/cooking/shopping-lists/general.md product/cooking/shopping-lists/lists-and-items.md
````
<details><summary>result, 2096 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-shelfie/41ae104c-277a-44de-8653-c388e816db53/tool-results/blc76ysp7.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat product/cooking/households/general.md product/cooking/households/webhooks-notifiers-actions.md product/accounts/general.md product/accounts/administration/general.md
````
<details><summary>result, 21138 chars</summary>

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
... [18638 more characters]
````
</details>

**6. Bash** 
````
cat technical/outgoing-requests.md; awk '/^## Constraints/{f=1} /^## (Decisions|Appendix)/{f=0} f{print FILENAME": "$0}' technical/*.md
````
<details><summary>result, 1585 chars</summary>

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
technical/database.md: ## Constraints
technical/database.md: 
technical/database.md: ### Database changes come with migrations for both databases
technical/database.md: 
technical/database.md: Every change of the database schema comes with a migration that works on both.
technical/outgoing-requests.md: # Requests and messages sent out
technical/outgoing-requests.md: 
technical/translations.md: ## Constraints
technical/translations.md: 
technical/translations.md: ### Only the en-US texts are edited by hand
technical/translations.md: 
technical/translations.md: A new or changed text is added to the en-US locale files only.
technical/translations.md: All other locales are managed through Crowdin and are never modified.
technical/translations.md: Tests do not hardcode non-English translations.
technical/web-app.md: # Web app
technical/web-app.md:
````
</details>

**7. Bash** 
````
cd /work/shelfie && cat docs/spec/product/cooking/households/preferences-and-profile.md | head -80; cat docs/spec/product/accounts/administration/scheduled-tasks.md; grep -rniE 'supermarket|delivery service|grocer' mealie frontend/app docs/docs --include=*.py --include=*.vue --include=*.ts --include=*.md -l | grep -v '/lang/' | head; ls mealie/services mealie/services/scheduler mealie/services/scheduler/tasks; grep -n . CONTRIBUTING.md | sed -n '/Writing Style/,+30p'
````
<details><summary>result, 11307 chars</summary>

````
# Household preferences

## Goals

As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.

As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.

As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.

As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.

As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest something we haven't had in a while.

As a flatmate I want my profile to offer only the things I am allowed to do, so that I don't keep running into doors that are closed to me.

As the flatmate who keeps our kitty I want to look up at the end of the month what was bought, so that I can settle up with the others.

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

A household created without preferences is private, and its recipes are not public, when its g
... [8807 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat shopping-lists/general.md
````
<details><summary>result, 3144 chars</summary>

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
... [644 more characters]
````
</details>

**9. Bash** 
````
cat shopping-lists/lists-and-items.md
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

**10. Bash** 
````
cd /work/shelfie/docs/spec/product/ && grep -hE '^#{1,4} ' cooking/shopping-lists/recipes-on-lists.md cooking/shopping-lists/web-app-pages.md; grep -rnE 'DAILY_SCHEDULE|TZ|time zone of|server local' . | head -20; ls ..; 
````
<details><summary>result, 3938 chars</summary>

````
# Shopping for recipes
## Goals
## Rules
### Recipes on lists
#### Adding recipes puts their ingredients on the list
#### Foods on hand are left off when a whole recipe is added
#### A recipe used as an ingredient contributes its own ingredients
#### Removing a recipe takes its share off the items
#### A list shows a recipe while unchecked items draw on it
### Adding recipes in detail
#### On hand is judged by the list's household
#### All recipes are checked before adding
#### Adding a recipe answers with the list
#### Named ingredients are taken as sent
#### An empty selection still records the recipe
#### Repeated ingredients of one recipe
#### Adding a negative number of times
#### Older single-recipe add call
### Removing recipes in detail
#### Removal can merge and announce
#### Removing a recipe that is not there
#### Removing from an unknown list fails
#### Checked items do not hold up the count
#### Rounding leftovers count as zero
### Add to List dialog for recipes
#### Choosing the list
#### Creating a list inside the dialog
#### Ingredients are ticked unless on hand
#### Recipes used as ingredients get their own block
#### Outcome of adding
# Shopping pages
## Goals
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
#### Manage Labels leaves the list
#### Linked recipes under the list
#### Seeing which recipes an item is for
#### Keeping the screen awake
### Adding and editing items in the web app
#### Typed text becomes a food only on an exact match
####
... [1438 more characters]
````
</details>

I'm writing the spec entry now: a new file for delivery orders, plus the few existing sentences it affects. I'm checking the spec checker and commit format first.


**11. Bash** 
````
cd /work/shelfie && ls ci; cat ci/*spec* 2>/dev/null | head -80; grep -n "shopping\|Choosing events" -i docs/spec/product/cooking/households/webhooks-notifiers-actions.md | head
````
<details><summary>result, 6204 chars</summary>

````
check-spec.sh
github-workflow.yml
spec.markdownlint.json
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $
... [3704 more characters]
````
</details>

**12. Write** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/shopping-lists/delivery-orders.md",
 "content": "# Delivery orders\n\n## Goals\n\nAs a household we want what is open on our shopping list to be ordered from our supermarket's delivery service every evening by itself, so that the food arrives without anybody having to place the order.\n\n## Rules\n\n### Delivery orders\n\nOrdering a shopping list from the supermarket, with nobody there to confirm it.\n\n#### A household switches delivery orders on itself\n\nDelivery orders are off until a member who may manage the household connects the household's account with the delivery service, chooses one shopping list and switches them on.\nOnly such a member changes any of this or switches it off.\nDeleting the chosen list switches delivery orders off.\nThe delivery address, the delivery time and the payment are those of the account with the delivery service.\n\n#### The open items are ordered every evening without asking\n\nEvery evening at the household's ordering time, all unchecked items of the chosen list are sent to the delivery service as a binding order.\nNobody has to confirm it, so whatever any member has put on the list by then is bought.\nThe ordering time is in the server's local time and is 20:00 until the household chooses another.\nThere is at most one order per household and day, and none when no item is open.\nAn evening missed by more than 60 minutes is [not made up](../../general.md#scheduled-messages-are-not-sent-late-in-a-heap).\n\n#### Only an article that clearly fits is ordered\n\nAn item is ordered only when it is clear which article of the supermarket is meant.\nOf that article the fewest packs are ordered that cover the item's quantity, and one pack for an item without a quantity.\nAn item with no clearly fitting article, with an article that is not available or with a negative quantity is not ordered and stays open.\nNo other article is ordered in its place.\n\n#### Ordered items are checked off\n\nOnce the delivery service has accepted the order, the items in it are checked off, so that they are not ordered again.\nItems that were not ordered stay unchecked.\nWhat is added to the list while the order is being placed stays open, also when it is added to an item that is being ordered.\nA member who unchecks an ordered item has it ordered again the next evening.\n\n#### The household learns what was ordered\n\nFor every evening with open items, the household's members can see when the order was placed, which articles and how many packs it holds, which items were left out and why, or why nothing was ordered.\nThe household's notifiers that chose delivery orders get [one message](../../general.md#one-action-sends-at-most-one-notification) about it.\n\n#### A refused order leaves the list as it is\n\nWhen the delivery service refuses the order or cannot be reached before anything is sent, for instance below its minimum order value or with a sign-in that no longer works, no it
... [510 more characters]
````
<details><summary>result, 169 chars</summary>

````
File created successfully at: /work/shelfie/docs/spec/product/cooking/shopping-lists/delivery-orders.md (file state is current in your context — no need to Read it back)
````
</details>

**13. Write** 
````
{
 "file_path": "/work/shelfie/docs/spec/open.md",
 "content": "# Open questions\n\n## The open items are ordered every evening without asking\n\nWhich supermarket and delivery service is it, and does it let another program place an order for your account?\nThe [entry](product/cooking/shopping-lists/delivery-orders.md#the-open-items-are-ordered-every-evening-without-asking) says that the product places a binding order. The code connects to no delivery service.\n\n- It offers this: name it, and the order is built for this service.\n- It only lets a program fill the basket: somebody has to confirm each order, so it is not by itself. Say whether that is enough.\n- It offers neither: this can't be built as asked. Name another service or drop the request.\n"
}
````
<details><summary>result, 127 chars</summary>

````
File created successfully at: /work/shelfie/docs/spec/open.md (file state is current in your context — no need to Read it back)
````
</details>

**14. Bash** 
````
cd /work/shelfie/docs/spec && python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w').write(s.replace(a,b))
sub('product/cooking/shopping-lists/general.md','checks items off and orders them by label.\n','checks items off and orders them by label.\nIt can have the open items of one list [ordered from a delivery service](delivery-orders.md#the-open-items-are-ordered-every-evening-without-asking).\n')
sub('product/cooking/households/webhooks-notifiers-actions.md','All have create, update and delete, except users, which has only a new user joining.','All have create, update and delete, except users, which has only a new user joining.\nOne more box is for [delivery orders](../shopping-lists/delivery-orders.md#the-household-learns-what-was-ordered).')
sub('product/accounts/administration/scheduled-tasks.md','A task that fails is logged and does not stop the others.\n','A task that fails is logged and does not stop the others.\nShopping lists are also [ordered each evening](../../cooking/shopping-lists/delivery-orders.md#the-open-items-are-ordered-every-evening-without-asking), at each household\'s own time.\n')
E
cd /work/shelfie && git diff --stat; which lychee markdownlint-cli2; git add docs/spec && git commit -qm "docs(spec): add evening delivery orders for shopping lists

The spec says that the open items of one shopping list go to the
supermarket delivery service each evening. One question for the owner
is in docs/spec/open.md.

Code: none (follows)
````
<details><summary>result, 706 chars</summary>

````
 docs/spec/product/accounts/administration/scheduled-tasks.md       | 1 +
 docs/spec/product/cooking/households/webhooks-notifiers-actions.md | 1 +
 docs/spec/product/cooking/shopping-lists/general.md                | 1 +
 3 files changed, 3 insertions(+)
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
🔍 8 Total (in 3ms) 🔗 6 Unique ✅ 6 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 1 issue in 1 file
product/cooking/shopping-lists/delivery-orders.md:9 error MD024/no-duplicate-heading Multiple headings with the same content [Context: "Delivery orders"]
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**15. Bash** 
````
f=docs/spec/product/cooking/shopping-lists/delivery-orders.md && sed -i 's/^### Delivery orders$/### Ordering from the supermarket/; s/get \[one message\](..\/..\/general.md#one-action-sends-at-most-one-notification) about it\./get one message about it./' $f && git add $f && git commit -q --amend --no-edit && sh ci/check-spec.sh HEAD~1; git status --short; git log -1 --format=%B; grep -n "one message\|^###" $f
````
<details><summary>result, 1170 chars</summary>

````
🔍 7 Total (in 3ms) 🔗 5 Unique ✅ 5 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
docs(spec): add evening delivery orders for shopping lists

The spec says that the open items of one shopping list go to the
supermarket delivery service each evening. One question for the owner
is in docs/spec/open.md.

Code: none (follows)

9:### Ordering from the supermarket
13:#### A household switches delivery orders on itself
20:#### The open items are ordered every evening without asking
28:#### Only an article that clearly fits is ordered
35:#### Ordered items are checked off
42:#### The household learns what was ordered
45:The household's notifiers that chose delivery orders get one message about it.
47:#### A refused order leaves the list as it is
52:#### An order with an unknown outcome stops further orders
[This command modified 1 file you've previously read: docs/spec/product/cooking/shopping-lists/delivery-orders.md. Call Read before editing.]
````
</details>

I wrote the request into the spec and committed it on this branch with `Code: none (follows)`. The main entry is `docs/spec/product/cooking/shopping-lists/delivery-orders.md`.

**One question for you, in `docs/spec/open.md`:** which supermarket delivery service is it, and can another program place an order with it? The code connects to none today. The spec check fails only because this question is open, and will until you answer it.

What the spec now says that you didn't ask for:
1. **An order with an unknown outcome stops further orders:** nothing is resent until a household manager says whether it arrived.
2. **The open items are ordered every evening without asking:** at 20:00 server time unless changed, including anything any member added. I set no spending limit.
3. **Only an article that clearly fits is ordered:** no substitutes, the fewest packs that cover the amount, and unclear items stay on the list.
4. **Ordered items are checked off:** this happens when the order is accepted, not delivered, so a ticked item may still fail to arrive.
5. **A household switches delivery orders on itself:** off by default, managers only, for one chosen list.
6. **The household learns what was ordered:** a record members can see, plus one message to notifiers that chose it.
7. **A refused order leaves the list as it is:** it's tried again the next evening.
8. **Scheduled messages are not sent late:** this existing rule means an evening missed by over 60 minutes is skipped.

No decisions changed.

Unrelated to this change: in `scheduled-tasks.md`, the sentence about `DAILY_SCHEDULE_TIME` reads `"Households":MM` where it probably means `HH:MM`. I left it as it was.
