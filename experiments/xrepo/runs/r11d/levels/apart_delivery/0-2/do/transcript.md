# 0-2 / do


**1. Bash** Show repo state and spec index
````
git status && git log --oneline | head -15 && ls . docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7508 chars</summary>

````
On branch change
nothing to commit, working tree clean
dd21f61 Start
.:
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

docs/spec:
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stor
... [5008 more characters]
````
</details>

**2. Bash** Read glossary, stories, general files and headings
````
cd /work/shelfie/docs && ls -R spec; [ -f spec/glossary.md ] && cat spec/glossary.md; cd spec; for f in $(find stories -type f) $(find . -name 'general*.md'); do echo "=== $f"; cat $f; done; echo; grep -rn '^### \|^## ' product technical
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (170.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/a56a58a3-f644-4395-b7d2-8f3971eda61c/tool-results/b8235zd2g.txt

Preview (first 2KB):
spec:
README.md
product
stories
technical

spec/product:
accounts
cooking
general.md

spec/product/accounts:
administration
general.md
users

spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

spec/stories:
accounts
cooking
general.md

spec/stories/accounts:
administration.md
...
</persisted-output>
````
</details>

**3. Bash** Read stories part one
````
cd /work/shelfie/docs/spec; cat stories/general.md stories/accounts/*.md; ls -R stories
````
<details><summary>result, 12183 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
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

As a family's administrator I want to take a copy of everything away from the machine i
... [9683 more characters]
````
</details>

**4. Bash** Read cooking goals
````
cd /work/shelfie/docs/spec; tail -n +1 stories/cooking/*.md; find stories/cooking -type d
````
<details><summary>result, 20273 chars</summary>

````
==> stories/cooking/foods-units-labels.md <==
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

As a family that writes in its own language I want the ready-made words in that language, so that nobody has to 
... [17773 more characters]
````
</details>

**5. Bash** Read general rules on the way to shopping lists
````
cd /work/shelfie/docs/spec; cat product/general.md product/cooking/general.md product/cooking/shopping-lists/general.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/a56a58a3-f644-4395-b7d2-8f3971eda61c/tool-results/bc15koffw.txt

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

**6. Bash** Read technical general files
````
cd /work/shelfie/docs/spec; cat technical/general*.md; ls -R technical; wc -c product/cooking/shopping-lists/*.md product/cooking/households/*.md
````
<details><summary>result, 639 chars</summary>

````
cat: 'technical/general*.md': No such file or directory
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
 2718 product/cooking/shopping-lists/general.md
14517 product/cooking/shopping-lists/lists-and-items.md
 5659 product/cooking/shopping-lists/recipes-on-lists.md
12333 product/cooking/shopping-lists/web-app-pages.md
 1042 product/cooking/households/general.md
 7688 product/cooking/households/members-and-invitations.md
 7553 product/cooking/households/preferences-and-profile.md
14730 product/cooking/households/webhooks-notifiers-actions.md
66240 total
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/a56a58a3-f644-4395-b7d2-8f3971eda61c/tool-results/bc15koffw.txt"
}
````
<details><summary>result, 32908 chars</summary>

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
... [30408 more characters]
````
</details>

**8. Bash** Read shopping list rules
````
cd /work/shelfie/docs/spec; cat product/cooking/shopping-lists/lists-and-items.md product/cooking/shopping-lists/recipes-on-lists.md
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

**9. Bash** Read web app pages and households general
````
cd /work/shelfie/docs/spec; cat product/cooking/shopping-lists/web-app-pages.md product/cooking/households/general.md
````
<details><summary>result, 13318 chars</summary>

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
... [10818 more characters]
````
</details>

**10. Bash** Read technical constraints and related headings
````
cd /work/shelfie/docs/spec; cat technical/outgoing-requests.md technical/code.md technical/stored-data.md; grep -n '^## \|^### ' product/cooking/households/*.md product/accounts/administration/scheduled-tasks.md product/accounts/administration/backups-and-maintenance.md product/cooking/foods-units-labels/general.md product/accounts/general.md product/accounts/administration/general.md
````
<details><summary>result, 8494 chars</summary>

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
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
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
product/cooking/households/general.md:5:## Rules
product/cooking/households/general.md:7:### Pages for managing the household redirect
product/cooking/households/general.md:11:### The profile offers only what one may do
product/cooking/households/general.md:15:### Household data is forgotten on sign-out
product/cooking/households/general.md:19:### Household: a part of a group with its own members and preferences
product/cooking/households/members-and-invitations.md:3:## Rules
product/cooking/households/members-and-invitations.md:5:### An invitation gives no more than the inviter has
product/cooking/households/members-and-
... [5994 more characters]
````
</details>

**11. Bash** Check scheduled tasks, CI spec check and existing code
````
cd /work/shelfie; cat docs/spec/product/accounts/administration/scheduled-tasks.md; ls ci; cat ci/*spec* 2>/dev/null; grep -rniE 'supermarket|delivery service|grocer' mealie frontend/app --include=*.py --include=*.ts --include=*.vue | head; grep -n -A8 'time of day\|UTC\|local time' docs/spec/product/cooking/households/webhooks-notifiers-actions.md | head -50; git branch -a
````
<details><summary>result, 11782 chars</summary>

````
# Recurring work

## Rules

### Scheduled tasks

Work the application does on a schedule without anybody asking.

#### Tasks run every five minutes, hourly and daily

While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
A task that fails is logged and does not stop the others.

#### A daily task deletes what has expired

Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.

#### A daily task keeps at most 100 checked items per shopping list

Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
Unchecked items stay, and the removal is announced like any other.

### Scheduler

The running application starts recurring tasks itself, at fixed intervals and once a day.

#### No task runs at the moment of startup

The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
Runs missed while it was stopped are not made up.

#### Tasks of one interval run one after another

The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so long runs push later ones back.

#### The daily time is fixed at startup

The local daily time is turned into UTC once, at startup, and then repeats every 24 hours.
After a daylight saving change the daily tasks run an hour off until a restart.

#### An impossible daily time stops the daily tasks

A DAILY_SCHEDULE_TIME that is not two numbers falls back to 23:45.
One made of numbers outside the clock, such as 25:00, is not caught, and no daily task runs.

#### Trimming lists also tidies recipe links

When the daily trim removes checked items, a list also drops references to recipes that none of its items use any more.
check-spec.sh
github-workflow.yml
spec.markdownlint.json
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces 
... [9282 more characters]
````
</details>

I've read the spec and the related rules, and I'm now writing the new entries. One existing goal conflicts with the request: somebody should look over the list before anything is bought.


**12. Bash** Write spec entry, goal and open questions, then run spec check
````
cd /work/shelfie/docs/spec
cat > product/cooking/shopping-lists/delivery-orders.md <<'EOF'
# Delivery orders

## Rules

### A household can have its list ordered every evening

A household can have the open items of one of its shopping lists ordered from its supermarket's delivery service, every day at an evening time it chooses, without anybody doing anything.
Open items are the unchecked ones.
This is off until the household switches it on and names the list and the time; deleting that list switches it off.
An evening missed by more than 60 minutes, for instance while the server was down, is left out.

### Setting up orders takes the permission to manage the household

Only members who may manage the household connect its account at the delivery service, choose the list and the time, and switch ordering on or off.
Any member can see whether it is on, for which list and at what time.
Delivery address, delivery time and payment are those of the household's account at the service.

### An order covers what each item asks for

Each open item is ordered as the fewest packs that cover its amount, and an item without an amount as one pack.
Where the product can't tell for certain which product is meant or how many packs cover the amount, it orders nothing for that item, which stays open.
With no open item that can be ordered, no order is placed.

### Ordered items are checked off

Once the service has accepted an order, the items in it are checked off and their food counts as [bought and so on hand](../general.md#what-was-bought-is-on-hand).
What the service did not accept stays open and is tried again the next evening.
What somebody adds while an order is being placed stays open.

### Nothing is ordered twice

A household gets at most one order a day.
When the product can't tell whether an order went through, it does not send it again, switches the household's ordering off and says so, so that somebody can look at the account at the service first.

### The household learns what was ordered

The list's page shows the last attempt: when it was, what was ordered, what stayed open and, if it failed, why.
The household's notifiers that ask for it get the same as one message, also when the whole order was refused, for instance for being below the service's smallest order.
EOF
python3 - <<'EOF'
p='stories/cooking/shopping-lists.md'
s=open(p).read().rstrip('\n')
s+="""

### Delivery orders

As a household we want what is still to be bought to be ordered from our supermarket's delivery service each evening by itself, so that nobody has to remember to order it.
"""
open(p,'w').write(s)
EOF
cat > open.md <<'EOF'
# Open questions

## Which supermarket, and may the product order there?

[A household can have its list ordered every evening](product/cooking/shopping-lists/delivery-orders.md#a-household-can-have-its-list-ordered-every-evening) says "its supermarket's delivery service", without a name.
The product orders nothing anywhere today.
Name the service and s
... [1145 more characters]
````
<details><summary>result, 372 chars</summary>

````
🔍 6 Total (in 4ms) 🔗 5 Unique ✅ 4 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 84 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
 M docs/spec/stories/cooking/shopping-lists.md
?? docs/spec/open.md
?? docs/spec/product/cooking/shopping-lists/delivery-orders.md
````
</details>

**13. Bash** Read commit message writing rules
````
cd /work/shelfie; grep -n -A20 'Writing Style' CONTRIBUTING.md
````
<details><summary>result, 1593 chars</summary>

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
````
</details>

**14. Bash** Commit the spec changes
````
cd /work/shelfie; git add docs/spec && git commit -q -F - <<'EOF'
docs: add the spec for evening delivery orders of shopping lists

The owner wants the open items of a household's shopping list ordered from the supermarket each evening.
The spec adds rules and one goal.
docs/spec/open.md asks which delivery service to use.
It also asks about a goal that requires a person to look at the list before a purchase.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 86 chars</summary>

````
82cba6b docs: add the spec for evening delivery orders of shopping lists
dd21f61 Start
````
</details>

I wrote the spec and committed it on this branch with `Code: none (follows)`. It's not ready to build until you answer two questions in `docs/spec/open.md`, and the spec check stays red until then (that file is its only complaint):

1. **Which supermarket?** You didn't name it, and it has to let other software place orders.
2. **Should somebody look first?** An existing goal under "Shopping pages" says nothing is bought before one of the family has looked over the list. I wrote the ordering as fully automatic, as you asked, and left that goal unchanged.

The new rules are in `product/cooking/shopping-lists/delivery-orders.md`. These go beyond your request, so please check them:

- **Nothing is ordered twice:** at most one order a day; if it's unclear whether one went through, ordering switches off.
- **Ordered items are checked off:** once the order is accepted, they also count as on hand, before delivery.
- **An order covers what each item asks for:** fewest packs, one if no amount; unclear items stay open. No spending limit.
- **A household can have its list ordered every evening:** off by default, one chosen list; an evening missed by over 60 minutes is skipped.
- **Setting up orders:** only household managers; address, delivery time and payment come from the supermarket account.
- **The household learns what was ordered:** shown on the list page and sent to notifiers that ask for it.

I also added a goal under "Delivery orders" in `stories/cooking/shopping-lists.md`; its "so that nobody has to remember to order it" is my wording. No decisions changed.
