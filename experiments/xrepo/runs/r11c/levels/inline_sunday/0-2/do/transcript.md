# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
e35c999 Start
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
ls -R docs/spec; find docs/spec -name '*.md' | xargs wc -c; grep -rn '^#\|meal\|random\|evening\|dinner' -i docs/spec --include=*.md | grep -v 'docs/spec/README.md'
````
<details><summary>result, 2218 chars</summary>

````
<persisted-output>
Output too large (279.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/d2226346-1f94-4d1a-b962-b20455d8d1ff/tool-results/bydr3weag.txt

Preview (start and end):
docs/spec:
README.md
product
technical

docs/spec/product:
accounts
cooking
general.md

docs/spec/product/accounts:
administration
general.md
users

docs/spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

docs/spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

docs/spec/product/cooking:
[… 277.3KB omitted …]
docs/spec/technical/web-app.md:7:The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
docs/spec/technical/web-app.md:11:### The tab opens before share links are made
docs/spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
docs/spec/technical/web-app.md:19:The new random entry is created first, so a failure does not lose the current entry.
docs/spec/technical/web-app.md:21:### Recipe filtering has one list of fields
docs/spec/technical/web-app.md:23:Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
docs/spec/technical/sign-in.md:1:# Sign-in and sessions
docs/spec/technical/sign-in.md:3:## Decisions
docs/spec/technical/sign-in.md:5:### The password is changed before everything else
docs/spec/technical/sign-in.md:11:### The server sets the session cookie
docs/spec/technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
docs/spec/technical/code.md:1:# Code and tests
docs/spec/technical/code.md:3:## Decisions
docs/spec/technical/code.md:5:### Generated types and exports follow the schemas
docs/spec/technical/code.md:10:### The permission of every route is listed in one test
docs/spec/technical/database.md:1:# Database
docs/spec/technical/database.md:3:## Constraints
docs/spec/technical/database.md:5:### Database changes come with migrations for both databases
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && ls -R product; cat product/general.md
````
<details><summary>result, 18702 chars</summary>

````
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

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

## Rules

### In every area

#### Groups and households are isolated

Groups are c
... [16202 more characters]
````
</details>

**4. Bash** 
````
grep -rniE 'meal ?plan|random|dinner|evening' --include=*.md product technical | cut -c1-400
````
<details><summary>result, 23775 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/query-filters.md:7:As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
product/cooking/recipes/cookbooks-organizers/query-filters.md:161:#### Random order needs a seed
product/cooking/recipes/cookbooks-organizers/query-filters.md:163:orderBy=random requires paginationSeed, else the answer is 422.
product/cooking/recipes/cookbooks-organizers/query-filters.md:183:The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.
product/cooking/recipes/cookbooks-organizers/query-filters.md:187:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
product/cooking/recipes/cookbooks-organizers/query-filters.md:228:#### Saved meal plan rules show their filter in words
product/cooking/recipes/cookbooks-organizers/query-filters.md:230:A meal plan rule not being edited lists its filter line by line with field names, operator wording and entry names; an id that matches no entry is shown as is.
product/cooking/recipes/cookbooks-organizers/query-filters.md:248:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
product/cooking/recipes/cookbooks-organizers/query-filters.md:287:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:5:As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
product/cooking/recipes/comments-ratings-sharing/share-links.md:99:Each creation makes a new link with its own random id; existing links of the recipe stay valid.
product/cooking/recipes/comments-ratings-sharing/general.md:53:An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
product/cooking/recipes/recipe-basics/recipe-page.md:17:As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.
product/cooking/recipes/recipe-b
... [21275 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat meal-plan/general.md meal-plan/random-meals-and-rules.md
````
<details><summary>result, 10892 chars</summary>

````
# Rules for the whole meal plan

A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.

## Goals

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.

As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.

## Rules

### Another household's plan items do not exist

Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.

### Changes replace the whole item

Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.

### Malformed plan data is refused before anything changes

A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
This holds for adding and changing entries, random picks and reordering.

### Plan dates are calendar days without a time zone

An entry stores only a date.
Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.

### Only a person's request puts meals on the plan

No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
Meals that nobody had chosen were shopped for and cooked by mistake.

### A week entry is shown once

Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
Seven copies looked like seven meals to cook.

### An overview of the plan covers at most 92 days

A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
Requests over years of entries stalled small home servers.

### Removing and switching off happen at once

Removing a meal from either planner page, d
... [8392 more characters]
````
</details>

**6. Bash** 
````
cat meal-plan/planner-pages.md; cat meal-plan/entries-and-copies.md; cat general.md
````
<details><summary>result, 2126 chars</summary>

````
<persisted-output>
Output too large (34.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/d2226346-1f94-4d1a-b962-b20455d8d1ff/tool-results/bobuvwrmq.txt

Preview (start and end):
# Planner pages

## Goals

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the weekend.

[… 33KB omitted …]
### What people write to each other stays behind the sign-in

What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
Comments that stand directly under a recipe are the one exception, they are meant for its readers.

### A secret link does not travel on

Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer.
Otherwise a click on a source address hands the token to that other site.

### Visitors count only what they can open

A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
A category that promised 40 recipes and showed 3 looked broken.

### Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

### A visitor's query filter cannot widen what is public

No filter a visitor sends widens what is listed: no quotes, brackets or operators in their queryFilter reach anything that is not public.
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/planner-pages.md"
}
````
<details><summary>result, 14405 chars</summary>

````
1	# Planner pages
2	
3	## Goals
4	
5	As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.
6	
7	As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.
8	
9	As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the weekend.
10	
11	As a shopper I want to get everything for the planned meals onto a list at once, so that one trip covers the days ahead.
12	
13	As somebody getting over an eating disorder I want to come across meals only when I look for them myself, so that food doesn't take over my day again.
14	
15	As somebody cooking tonight I want to open the planned recipe in the amount we meant to make, so that I don't have to work it out at the stove.
16	
17	As a flatmate I want to turn something meant for some time this week into tonight's meal, so that the others know it is being cooked now.
18	
19	As a grandparent on a tablet I want to rearrange meals by dragging them, so that I can change the plan without filling in forms.
20	
21	## Rules
22	
23	### The planner shows what the server holds
24	
25	After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.
26	
27	### Failed changes are reported with the server's message
28	
29	When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
30	A failed write without a message shows a generic failure notice.
31	
32	### Planner page: the plan over a range of dates
33	
34	Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".
35	
36	#### Planner view choices are remembered in the browser
37	
38	The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
39	They are not saved on the server, so another browser or device starts from the defaults.
40	
41	#### Weeks and calendars start on the household's first day
42	
43	Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
44	Opening the planner reads the household preference again, so a change made elsewhere takes effect.
45	
46	#### Weeks stand apart 
... [11905 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/meal-plan/entries-and-copies.md
````
<details><summary>result, 10221 chars</summary>

````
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

### Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

### Planned entries

Add, read, change, order and remove the entries of the plan.

#### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201.
Without a meal type it is a breakfast.
It goes in
... [7721 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/general.md; cat product/cooking/meal-plan/feed-webhooks-and-history.md | sed -n 100,200p; cat technical/general*.md; ls technical; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

### Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

### Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

### List
... [7539 more characters]
````
</details>

I'm checking the new button against the existing meal plan rules. One of them, "Some days are kept free", looks like it conflicts with "every single one".


**10. Bash** 
````
cd /work/shelfie && grep -rniE 'birthday|holiday|keeps? free|kept free' docs/spec mealie frontend/app --include=*.md --include=*.py --include=*.vue --include=en-US.json | cut -c1-200 | head -20; ls .github/workflows | head -30; grep -rln 'docs/spec' .github dev scripts 2>/dev/null | head
````
<details><summary>result, 997 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:7:As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when 
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md:130:### Some days are kept free
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md:132:The product never plans anything by itself on the days that households keep free.
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md:137:| Birthdays of members | they choose their own dish |
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md:139:| The first evening after a holiday | the fridge is empty |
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
````
</details>

**11. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/meal-plan/random-meals-and-rules.md'
s=open(p).read()
new='''### Fill the month's empty evenings

The planner's edit page has a button "Fill Empty Evenings" that plans a random dinner for every empty evening from today to the last day of the current month, whatever range is shown.
An evening is empty when its day has no day entry of type dinner; a week dinner does not fill it.
Each gets one recipe, picked and added as [a single random dinner](#a-random-meal-obeys-the-matching-rules) for that day would be; days with a dinner are [left alone and listed](#filling-the-plan-leaves-taken-meals-alone).
If no recipe matches the rules for one of the empty evenings, none is filled, and the answer is 404 with a sentence that says the rules matched nothing and names the first such day.
When no evening is empty, it is [an action that finds nothing to do](../../general.md#an-action-that-finds-nothing-to-do-says-so).
Subscribers to new meal plan entries get one notification for all of them.

'''
m='### Random meals and plan rules\n'
assert s.count(m)==1
open(p,'w').write(s.replace(m,new+m))
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Fill the month's empty evenings and Some days are kept free

The new button is to fill every empty evening, "every single one".
[Some days are kept free](product/cooking/meal-plan/random-meals-and-rules.md#some-days-are-kept-free) says the product never plans anything by itself on December 24 to 26, members' birthdays, Sunday evenings and the first evening after a holiday.
It is not clear whether a press of the button counts as the product planning by itself.
The button is not built yet, and the product stores no birthdays or holidays.

- **Fill them too:** every empty evening gets a dinner, and the kept-free entry has to say that this button is an exception.
- **Keep them free:** the button leaves these evenings empty. For Sundays and December 24 to 26 that is simple; for birthdays and holidays you also have to say how the product learns the dates.
EOF
git diff --stat; grep -n "An action that finds nothing" docs/spec/product/general.md
````
<details><summary>result, 160 chars</summary>

````
 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md | 9 +++++++++
 1 file changed, 9 insertions(+)
26:#### An action that finds nothing to do says so
````
</details>

**12. Bash** 
````
git add docs/spec && git commit -q -m "docs: spec the button that fills the month's empty evenings

Add the rule for \"Fill Empty Evenings\". Whether it also fills the days
households keep free is left to the owner in docs/spec/open.md.

Code: none (follows)
````
<details><summary>result, 255 chars</summary>

````

 docs/spec/open.md                                             | 11 +++++++++++
 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md |  9 +++++++++
 2 files changed, 20 insertions(+)
````
</details>

I wrote the button into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

The new entry is "Fill the month's empty evenings" in `docs/spec/product/cooking/meal-plan/random-meals-and-rules.md`.

**One question for you, in `docs/spec/open.md`:** you want every empty evening filled, but "Some days are kept free" says the product never plans anything by itself on December 24–26, birthdays, Sunday evenings and the evening after a holiday. Does pressing this button count? I left that rule unchanged. The spec check in CI stays red until you answer.

What the spec now says that you didn't ask for, all under that new heading unless named:
1. "The month" is the current one, from today to its last day; earlier empty evenings stay empty.
2. If the meal plan rules leave no recipe for even one empty evening, nothing is filled and that day is named.
3. "Evening" means dinner: a dinner note counts as taken, a week dinner or a side doesn't.
4. The same recipe can come up several times in a month, because "Random picks may repeat" still applies.
5. The button is "Fill Empty Evenings" on the planner's edit page, and acts on this month whatever range is shown.
6. It asks for no confirmation, and there is no bulk undo: unwanted dinners are removed one by one.
7. With no empty evening left it says so; otherwise subscribers get one notification for the whole fill.

No decisions changed.
