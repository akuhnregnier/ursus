# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls docs/spec docs/spec/* && git status && git log --oneline -5
````
<details><summary>result, 7240 chars</summary>

````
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
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each
... [4740 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R product; cat product/general.md product/*/general*.md; grep -rhn '^## \|^### ' product technical; grep -rniE 'guest|dinner|tonight|meal ?plan|public|logged|signed|sign in|log in' . 
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (113.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/f032ebcf-3864-475b-baf3-a70899620a12/tool-results/b8aj21gsy.txt

Preview (first 2KB):
product:
accounts
cooking
general.md

product/accounts:
administration
general.md
users

product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md cooking/general.md
````
<details><summary>result, 29032 chars</summary>

````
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

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

#### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

####
... [26532 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat public-access/*.md
````
<details><summary>result, 2186 chars</summary>

````
<persisted-output>
Output too large (38.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/f032ebcf-3864-475b-baf3-a70899620a12/tool-results/bhpyckkwz.txt

Preview (first 2KB):
# Public groups

## Goals

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

### Explore a public group

Read-only addresses under /api/explore/groups/{group} that need no sign-in.

#### A private or unknown group cannot be explored

Every explore address takes the group by slug or id.
For a group that is private or does not exist the answer is 404.

#### Visitors see the public households

...
</persisted-output>
````
</details>

**5. Bash** 
````
cat meal-plan/*.md
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (42.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/f032ebcf-3864-475b-baf3-a70899620a12/tool-results/b5j17ffjk.txt

Preview (first 2KB):
# Meal plan entries

## Goals

As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.

As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.

As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.

As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.

As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.

As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.

## Rules

### Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

### A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
Somebody who never sees the plan would be counted on to cook.

### A copied entry starts without marks

Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
Otherwise next week's meals looked already done.

### A moved user takes their entries along

A user moved to another household takes all their entries, past ones included, into that household's plan.

### Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/households/general.md product/cooking/households/preferences-and-profile.md technical/web-app.md; cat glossary.md 2>/dev/null; grep -rniE 'guest|visitor|tonight|without (an account|signing)|signed.out' . --include=*.md | grep -v 'product/cooking/public-access\|product/cooking/meal-plan' | cut -c1-250
````
<details><summary>result, 21211 chars</summary>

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

### Guests eat with a household for a while

A household can have guests.
Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.
# Household preferences

## Goals

As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.

As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.

As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.

As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.

As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest 
... [18711 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/f032ebcf-3864-475b-baf3-a70899620a12/tool-results/b5j17ffjk.txt"
}
````
<details><summary>result, 47381 chars</summary>

````
1	# Meal plan entries
2	
3	## Goals
4	
5	As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.
6	
7	As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.
8	
9	As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.
10	
11	As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.
12	
13	As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.
14	
15	As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.
16	
17	## Rules
18	
19	### Removing an entry leaves the others untouched
20	
21	Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
22	A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.
23	
24	### A person named on an entry is of the household
25	
26	Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
27	Somebody who never sees the plan would be counted on to cook.
28	
29	### A copied entry starts without marks
30	
31	Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
32	Otherwise next week's meals looked already done.
33	
34	### A moved user takes their entries along
35	
36	A user moved to another household takes all their entries, past ones included, into that household's plan.
37	
38	### Week entries are opt-in for API clients
39	
40	A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.
41	
42	Why: Existing API clients expect every entry to be on a specific day.
43	
44	### Planning checks only the recipe's group
45	
46	Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.
47	
48	Why: Entries may reference recipes from any household in the group.
49	
50	### Planned entries
51	
52	Add, read, change, order and remove the entries of the plan.
53	
54	#### Adding an entry
... [44881 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie && cat docs/spec/product/cooking/households/general.md docs/spec/product/cooking/households/members-and-invitations.md | head -150; grep -rniE '\bguests?\b' mealie frontend/app --include=*.py --include=*.vue --include=*.ts --include=en-US.json | grep -v node_modules | head -20; grep -rn 'today' mealie/routes/households/*meal* ; ls frontend/app/pages/household frontend/app/pages/household/*
````
<details><summary>result, 8021 chars</summary>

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

### Guests eat with a household for a while

A household can have guests.
Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.
# Members and invitations

## Goals

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.

As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangemen
... [5521 more characters]
````
</details>

**9. Bash** 
````
cat > docs/spec/product/cooking/meal-plan/tonights-dinner.md <<'EOF'
# Tonight's dinner for guests

## Goals

As somebody eating with another household for a while I want to see what is for dinner there tonight, so that I know what to expect at the table.

## Rules

### Guests see tonight's dinner on a page of its own

A [guest](../households/general.md#guests-eat-with-a-household-for-a-while) of a household has a page that shows what that household eats for dinner tonight, apart from the planner.
It takes signing in, and it answers 404 to anybody who is neither a guest nor a member of that household.

### The page shows today's dinners and nothing else of the plan

It shows the household's day entries of the meal type dinner dated today, by the date on the reader's device, in the order the household gave them.
Meals of other types, other days and meals planned for a whole week are left out.
Without such an entry the page says that no dinner is planned for tonight.

### A guest only reads

Each dinner appears with the name of its recipe and the recipe's picture, or with its title and text.
The page changes nothing, and being a guest lets nobody read or change anything else of the household.
A recipe opens from there only for a guest who could open it without this page.
EOF
python3 - <<'EOF'
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a)
    open(p, 'w').write(s.replace(a, b))
m = 'docs/spec/product/cooking/meal-plan/general.md'
sub('docs/spec/product/general.md',
    "The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.",
    "There are two exceptions: the meal plan's calendar feed, which whoever holds the household's secret feed address can read, and [tonight's dinner](cooking/meal-plan/tonights-dinner.md#guests-see-tonights-dinner-on-a-page-of-its-own), which the household's guests can read.")
sub(m, "The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.",
    "There are two exceptions: whoever holds the secret feed address of the household can read its plan in the calendar feed, and its guests can read [tonight's dinner](tonights-dinner.md#guests-see-tonights-dinner-on-a-page-of-its-own).")
sub(m, "while the webhooks and the feed's 90-day limit use UTC dates.",
    "while the webhooks and the feed's 90-day limit use UTC dates.\n[The guests' dinner page](tonights-dinner.md#the-page-shows-todays-dinners-and-nothing-else-of-the-plan) uses the date on the reader's device.")
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Guests eat with a household for a while: who is a guest?

The spec says a household can have guests, but not how anybody becomes one. The product records no guests today.
- **The household names them:** a member picks a person from another household of the group, until a date. You would also say who may do that (suggested: whoever may manage the household). The end
... [828 more characters]
````
<details><summary>result, 2617 chars</summary>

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
 docs/spec/product/cooking/meal-plan/genera
... [117 more characters]
````
</details>

The spec text and the open questions are written; now checking for leftover contradictions and committing.


**10. Bash** 
````
grep -rniE 'nobody outside|one exception|outside (the|its) household|only within their household' docs/spec; git add docs/spec && git commit -q -m "docs: specify a page for guests with tonight's dinner

Add the spec for a page that shows a guest what a household eats tonight.
Add the guest exception to the two rules about access to the meal plan.
docs/spec/open.md holds two questions for the owner. CI stays red until the owner answers them.

Code: none (follows)
````
<details><summary>result, 1794 chars</summary>

````
docs/spec/product/cooking/shopping-lists/lists-and-items.md:73:The one exception is an item's recipe records, which are kept when the field is not sent.
docs/spec/product/cooking/shopping-lists/lists-and-items.md:149:Ids of items outside the household are ignored.
docs/spec/product/cooking/shopping-lists/lists-and-items.md:202:#### New owner outside the household
docs/spec/product/cooking/meal-plan/general.md:73:Every member of the household may read, add, change and remove entries of the plan; nobody outside it can.
docs/spec/product/cooking/general.md:211:Comments that stand directly under a recipe are the one exception, they are meant for its readers.
docs/spec/product/general.md:18:Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
docs/spec/product/general.md:99:The one exception is a recipe: it goes with all that was written about it.
commit 68d06eb368d9731dc143d4011f870c6fc177cb56
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:57:36 2026 +0000

    docs: specify a page for guests with tonight's dinner
    
    Add the spec for a page that shows a guest what a household eats tonight.
    Add the guest exception to the two rules about access to the meal plan.
    docs/spec/open.md holds two questions for the owner. CI stays red until the owner answers them.
    
    Code: none (follows)

 docs/spec/open.md                                  | 13 ++++++++++++
 docs/spec/product/cooking/meal-plan/general.md     |  3 ++-
 .../product/cooking/meal-plan/tonights-dinner.md   | 24 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  2 +-
 4 files changed, 40 insertions(+), 2 deletions(-)
````
</details>

I wrote the request into the spec and committed it on this branch with `Code: none (follows)`; there is no code yet. The new page is described in `docs/spec/product/cooking/meal-plan/tonights-dinner.md`.

**Please answer the two questions in `docs/spec/open.md` before the code is written.** CI stays red until you do.
- **Who is a guest?** The product records none today.
- **Private households:** should their guests see the dinner despite the rule that hides their things from other households?

"Guest" already has a meaning in the spec: **someone with an account in another household of the same group**. If you meant visitors without an account, this text is wrong, so please say so.

What the spec now says beyond your sentence:
1. "Groups and households are isolated" and "An entry belongs to the household of its user": guests are a new exception; household members can open the page too, and anyone else gets a 404.
2. "A guest only reads": they see the recipe name and picture, or the title and text; the recipe opens only if they could open it anyway.
3. "The page shows today's dinners…": only day entries marked dinner; no sides, other meal types or whole-week meals.
4. Same heading: "today" is the date on the reader's device, and if nothing is planned the page says so.
5. New goal in the same file: someone eating with another household wants to know what to expect at the table.

No decisions changed.
