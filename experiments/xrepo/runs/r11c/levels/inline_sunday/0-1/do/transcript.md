# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
250170c Start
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
find docs/spec -type f | xargs wc -c && find docs/spec -type f -name '*.md' ! -name README.md | sort | xargs grep -n '^#'; grep -rniE 'meal ?plan|random|dinner|evening' docs/spec
````
<details><summary>result, 2136 chars</summary>

````
<persisted-output>
Output too large (253.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/f442d5f0-05a7-4f85-8c90-680298422b4d/tool-results/b5ykqvovl.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 251.7KB omitted …]
docs/spec/product/accounts/users/accounts-and-profiles.md:137:The settings page lets a person choose recipes (default), meal planner or shopping lists as the page shown after sign-in.
docs/spec/product/general.md:5:A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
docs/spec/product/general.md:18:Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
docs/spec/product/general.md:20:The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
docs/spec/product/general.md:104:Times without a zone were shown hours off, and evening entries landed on the next day.
docs/spec/product/general.md:301:Duplicates in the meal plan had to be removed by hand.
docs/spec/technical/web-app.md:7:The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.
docs/spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
docs/spec/technical/web-app.md:19:The new random entry is created first, so a failure does not lose the current entry.
docs/spec/technical/web-app.md:23:Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
</persisted-output>
````
</details>

**3. Bash** 
````
ls -R docs/spec | head -80; grep -rliE 'meal ?plan' docs/spec; ls docs/spec/glossary.md docs/spec/open.md
````
<details><summary>result (error), 2465 chars</summary>

````
Exit code 2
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
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

docs/spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

docs/spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

docs/spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

docs/spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

docs/spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
docs/spec/product/cooking/households/preferences-and-profile.md
docs/spec/product/cooking/households/webhooks-notifiers-actions.md
docs/spec/product/cooking/households/general.md
docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
docs/spec/product/cooking/meal-plan/general.md
docs/spec/product/cooking/meal-plan/entries-and-copies.md
docs/spec/product/cooking/meal-plan/planner-pages.md
docs/spec/product/cooking/general.md
docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
docs/spec/product/accounts/administration/scheduled-tasks.md
docs/spec/product/accounts/users/accounts-and-profiles.md
docs/spec/product/general.md
docs/spec/technical/web-app.md
ls: cannot access 'docs/spec/glossary.md': No such file or directory
ls: cannot access 'docs/spec/open.md': No such file or directory
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
````
<details><summary>result, 16906 chars</summary>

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
... [14406 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/general.md product/cooking/meal-plan/general.md
````
<details><summary>result, 17227 chars</summary>

````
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

### Lists follow the
... [14727 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/meal-plan/random-meals-and-rules.md product/cooking/meal-plan/planner-pages.md
````
<details><summary>result, 19147 chars</summary>

````
# Meal plan rules

## Goals

As a tired cook I want a dish suggested for an empty evening, so that I don't have to think of one myself.

As a parent I want certain days to draw only from certain kinds of dishes, so that habits like a meatless day are kept without my watching over them.

As a vegetarian in a mixed household I want suggestions for some meals limited to what I can eat, so that I'm not left with a side of bread.

As a cook I want to swap a suggestion I don't fancy for another, so that chance helps me without deciding for me.

As somebody setting up our rules I want to know when they leave nothing to choose from, so that I can loosen them.

As a household that shares recipes with relatives I want to choose whose dishes get suggested, so that surprises come from cooking we like.

## Rules

### Filling the plan leaves taken meals alone

Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
People found a second dinner beside the one they had agreed on.

### Random meals and plan rules

The product picks a recipe for the plan, limited by the household's rules.

#### A household keeps plan rules

Under /api/households/mealplans/rules household members keep rules.
A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
An invalid query filter is refused.

#### A random meal obeys the matching rules

POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
A week entry matches only rules for all days.
Recipes of every household of the group qualify unless a rule limits households.
It is added and announced like any new entry.
If no recipe matches, the answer is 404 and nothing is added.

### Random picks and their rules

Plan rules are stored per household and narrow the recipes a random pick may choose from.

#### Without rules any recipe can be picked

When no rule matches the day and meal type, a random pick chooses among all recipes of the group.

#### Random picks may repeat

A random pick does not leave out recipes that are already planned or were made recently, unless a rule's filter does.

#### A random pick answers 200 with a plain entry

The call answers 200, not 201.
The entry has the recipe, a scale of 1
... [16647 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/meal-plan/entries-and-copies.md product/cooking/meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 19498 chars</summary>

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
... [16998 more characters]
````
</details>

**8. Bash** 
````
cat technical/general*.md technical/web-app.md; ls technical
````
<details><summary>result, 1118 chars</summary>

````
cat: 'technical/general*.md': No such file or directory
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

The request collides with a standing rule, "Some days are kept free", which covers Sunday evenings among others. I'll check the commit writing rules before editing.


**9. Bash** 
````
cd /work/shelfie && grep -n -A25 -i '# Writing Style' CONTRIBUTING.md; grep -rn -iE 'kept free|keep free|fill' docs/spec/product --include=*.md | head -20
````
<details><summary>result, 6193 chars</summary>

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
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:213:A rating row left at or set to 0 counts as not filled in, so the filter is not complete.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:5:As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never ha
... [3693 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/random-meals-and-rules.md"
}
````
<details><summary>result, 6243 chars</summary>

````
1	# Meal plan rules
2	
3	## Goals
4	
5	As a tired cook I want a dish suggested for an empty evening, so that I don't have to think of one myself.
6	
7	As a parent I want certain days to draw only from certain kinds of dishes, so that habits like a meatless day are kept without my watching over them.
8	
9	As a vegetarian in a mixed household I want suggestions for some meals limited to what I can eat, so that I'm not left with a side of bread.
10	
11	As a cook I want to swap a suggestion I don't fancy for another, so that chance helps me without deciding for me.
12	
13	As somebody setting up our rules I want to know when they leave nothing to choose from, so that I can loosen them.
14	
15	As a household that shares recipes with relatives I want to choose whose dishes get suggested, so that surprises come from cooking we like.
16	
17	## Rules
18	
19	### Filling the plan leaves taken meals alone
20	
21	Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
22	People found a second dinner beside the one they had agreed on.
23	
24	### Random meals and plan rules
25	
26	The product picks a recipe for the plan, limited by the household's rules.
27	
28	#### A household keeps plan rules
29	
30	Under /api/households/mealplans/rules household members keep rules.
31	A rule limits recipes by a query filter, for one weekday or all days and for one meal type or all types.
32	An invalid query filter is refused.
33	
34	#### A random meal obeys the matching rules
35	
36	POST /api/households/mealplans/random (date, optional endDate, meal type, dinner by default) adds one random recipe that satisfies all of the household's rules for that weekday or all days and that meal type or all types.
37	A week entry matches only rules for all days.
38	Recipes of every household of the group qualify unless a rule limits households.
39	It is added and announced like any new entry.
40	If no recipe matches, the answer is 404 and nothing is added.
41	
42	### Random picks and their rules
43	
44	Plan rules are stored per household and narrow the recipes a random pick may choose from.
45	
46	#### Without rules any recipe can be picked
47	
48	When no rule matches the day and meal type, a random pick chooses among all recipes of the group.
49	
50	#### Random picks may repeat
51	
52	A random pick does not leave out recipes that are already planned or were made recently, unl
... [3743 more characters]
````
</details>

**11. Bash** 
````
python3 -I - <<'EOF'
p='docs/spec/product/cooking/meal-plan/random-meals-and-rules.md'
s=open(p,encoding='utf-8').read()
new='''### Fill Month

One button plans random dinners for the rest of the month.

#### Fill Month plans a dinner on every empty evening

On the planner's edit page any member of the household can press Fill Month.
It adds a random recipe as dinner to every day from today to the end of the current month that has no day entry for dinner, going by the date on the member's device.
A dinner with only a title, such as eating out, takes its evening; a dinner planned for a whole week takes none.
It also fills the [days that are otherwise kept free](#some-days-are-kept-free).

#### Each evening of a filled month gets its own pick

Each dinner obeys the plan rules for its weekday and for dinner, like a [single random meal](#a-random-meal-obeys-the-matching-rules).
The same recipe may come up on several evenings.

#### The month is filled completely or not at all

If there is no recipe to pick for one of the empty evenings, nothing is added, and the message names the first such day.

### Some days are kept free
'''
old='### Some days are kept free\n'
assert s.count(old)==1
s=s.replace(old,new)
old='The product never plans anything by itself on the days that households keep free.\n'
assert s.count(old)==1
s=s.replace(old,old+'The one exception is [Fill Month](#fill-month-plans-a-dinner-on-every-empty-evening), which fills every empty evening.\n')
open(p,'w',encoding='utf-8').write(s)
EOF
wc -c docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
git diff --stat && git commit -qam "docs(spec): add the Fill Month button to the meal plan

The button plans a random dinner on each empty evening from today to
the end of the current month. It also fills the days that households
keep free.

Code: none (follows)
````
<details><summary>result, 257 chars</summary>

````
6892 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
 .../cooking/meal-plan/random-meals-and-rules.md     | 21 +++++++++++++++++++++
 1 file changed, 21 insertions(+)
8a734d5 docs(spec): add the Fill Month button to the meal plan
250170c Start
````
</details>

I added **Fill Month** to the spec in `docs/spec/product/cooking/meal-plan/random-meals-and-rules.md` and committed it with `Code: none (follows)`. No code has changed.

**Please check this first:** your rules said the product never plans anything on Sunday evenings, December 24–26, members' birthdays or the first evening after a holiday. Because you wrote "every single one", **Some days are kept free** now makes an exception, and Fill Month fills those evenings too. If you meant to keep them free, strike that exception before the code is written.

What the spec now says beyond your request:

1. **Fill Month plans a dinner on every empty evening:** it covers only today to month's end, so past days don't count as cooked dishes.
2. Same entry: it means the current month only, so on December 31 it can fill just that evening, not January.
3. **The month is filled completely or not at all:** one evening with no matching recipe means nothing is added.
4. **Each evening of a filled month gets its own pick:** plan rules apply, and a recipe may repeat.
5. **Fill Month plans a dinner on every empty evening:** "evening" means dinner; a dinner note takes it, a week dinner doesn't.
6. Same entry: any household member can press it, on the planner's edit page.
7. It asks for no confirmation and has no undo, so unwanted meals have to be removed one at a time.

No decisions changed.
