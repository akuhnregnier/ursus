# 0-1 / do


**1. Bash** 
````
git status && git log --oneline -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7031 chars</summary>

````
On branch change
nothing to commit, working tree clean
02d5386 Start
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

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -name '*.md' | xargs wc -c; cat glossary.md; grep -rn '^##\+ ' product technical; ls ..; ls ../..
````
<details><summary>result, 2162 chars</summary>

````
<persisted-output>
Output too large (203.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/91966cf9-451a-423c-9956-3364d1a3c1df/tool-results/bsd8xgqe6.txt

Preview (start and end):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 201.7KB omitted …]
technical/ai-imports.md:5:### AI recipes are built by one step-wise workflow that only drafts
technical/stored-data.md:3:## Decisions
technical/stored-data.md:5:### A day of cooking counts as its end
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/web-app.md:3:## Decisions
technical/web-app.md:5:### Household preferences are fetched again on entry
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/web-app.md:21:### Recipe filtering has one list of fields
technical/sign-in.md:3:## Decisions
technical/sign-in.md:5:### The password is changed before everything else
technical/sign-in.md:11:### The server sets the session cookie
technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
technical/code.md:3:## Decisions
technical/code.md:5:### Generated types and exports follow the schemas
technical/code.md:10:### The permission of every route is listed in one test
technical/database.md:3:## Constraints
technical/database.md:5:### Database changes come with migrations for both databases
docs
mkdocs.yml
overrides
spec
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
</persisted-output>
````
</details>

**3. Bash** 
````
find . -name '*.md' | grep -iE 'plan|general|glossary|household|shopping|rule'; 
````
<details><summary>result, 1242 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/general.md
./product/cooking/recipes/comments-ratings-sharing/general.md
./product/cooking/recipes/recipe-basics/general.md
./product/cooking/recipes/importing/general.md
./product/cooking/recipes/general.md
./product/cooking/households/members-and-invitations.md
./product/cooking/households/preferences-and-profile.md
./product/cooking/households/webhooks-notifiers-actions.md
./product/cooking/households/general.md
./product/cooking/foods-units-labels/general.md
./product/cooking/shopping-lists/web-app-pages.md
./product/cooking/shopping-lists/recipes-on-lists.md
./product/cooking/shopping-lists/lists-and-items.md
./product/cooking/shopping-lists/general.md
./product/cooking/meal-plan/feed-webhooks-and-history.md
./product/cooking/meal-plan/random-meals-and-rules.md
./product/cooking/meal-plan/general.md
./product/cooking/meal-plan/entries-and-copies.md
./product/cooking/meal-plan/planner-pages.md
./product/cooking/general.md
./product/cooking/public-access/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/general.md
./product/accounts/users/general.md
./product/accounts/general.md
./product/general.md
./glossary.md
````
</details>

**4. Bash** 
````
cat product/general.md product/cooking/general.md product/cooking/meal-plan/general.md product/cooking/meal-plan/random-meals-and-rules.md; cat glossary.md
````
<details><summary>result, 2115 chars</summary>

````
<persisted-output>
Output too large (39.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/91966cf9-451a-423c-9956-3364d1a3c1df/tool-results/bno4720q1.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 37.6KB omitted …]
After a rule is created the form is reset.

#### Weekday rules and week entries

When a particular weekday is chosen, a hint says that weekday rules skip week entries.
A sentence below the filter sums up which days and meal types the rule will apply to.

#### Rule cards

Each rule's card says which days and meal types it applies to and shows its filter as read-only text, with organizers as chips.
Edit opens or closes the form in the card; its update button is disabled while the filter is empty.

#### Rules are deleted without asking

Delete on a rule card removes the rule at once, with no confirmation.

### Some days are kept free

The product never plans anything by itself on the days that households keep free.
[The table](#days-that-are-kept-free) has all of them.

## Appendix

### Days that are kept free

| Day | Because |
|---|---|
| December 24 to 26 | the family decides together |
| Birthdays of members | they choose their own dish |
| Sunday evening | leftovers are eaten |
| The first evening after a holiday | the fridge is empty |
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
</persisted-output>
````
</details>

**5. Bash** 
````
cat technical/general*.md; ls technical; cat product/cooking/meal-plan/planner-pages.md
````
<details><summary>result, 13531 chars</summary>

````
cat: 'technical/general*.md': No such file or directory
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# Planner pages

## Goals

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the weekend.

As a shopper I want to get everything for the planned meals onto a list at once, so that one trip covers the days ahead.

As somebody getting over an eating disorder I want to come across meals only when I look for them myself, so that food doesn't take over my day again.

As somebody cooking tonight I want to open the planned recipe in the amount we meant to make, so that I don't have to work it out at the stove.

As a flatmate I want to turn something meant for some time this week into tonight's meal, so that the others know it is being cooked now.

As a grandparent on a tablet I want to rearrange meals by dragging them, so that I can change the plan without filling in forms.

## Rules

### The planner shows what the server holds

After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.

### Failed changes are reported with the server's message

When the server refuses a change to the plan, its message is shown as an error, such as "No recipes match your meal plan rules" for a random meal with no candidate.
A failed write without a message shows a generic failure notice.

### Planner page: the plan over a range of dates

Signed-in users open "Meal Planner" in the menu and see their household's plan for a range of dates, with a view page and an edit page, under the page title "Dinner This Week".

#### Planner view choices are remembered in the browser

The Weeks or Days mode and the default numbers of days and weeks are kept in the browser's local storage.
They are not saved on the server, so another browser or device starts from the defaults.

#### Weeks and calendars start on the household's first day

Week boundaries and calendar columns follow the household's first day of the week, Sunday if none is set.
Opening the planner reads the household preference again, so a change made el
... [11031 more characters]
````
</details>

**6. Bash** 
````
cat product/general.md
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

**7. Bash** 
````
cat product/cooking/general.md
````
<details><summary>result, 12125 chars</summary>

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
... [9625 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/meal-plan/general.md
````
<details><summary>result, 5101 chars</summary>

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
... [2601 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/meal-plan/random-meals-and-rules.md | head -c 19000
````
<details><summary>result, 5887 chars</summary>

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
... [3387 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/meal-plan/entries-and-copies.md product/cooking/meal-plan/feed-webhooks-and-history.md; cat product/cooking/households/general.md
````
<details><summary>result, 21162 chars</summary>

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
... [18662 more characters]
````
</details>

I'm reading the meal plan spec. One thing to check: a standing rule keeps certain days free, which clashes with "every single one". Next I'll see what the product knows about those days.


**11. Bash** 
````
cd /work/shelfie && grep -rniE 'birthday|birth_?date|date_of_birth|holiday' mealie --include=*.py | head; grep -rniE 'birthday|holiday|kept free|kept-free' docs/spec | grep -v '^docs/spec/product/cooking/meal-plan/random'; wc -c docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
````
<details><summary>result, 285 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:7:As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
5888 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
````
</details>

**12. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/meal-plan/random-meals-and-rules.md'
s=open(p).read()
new='''#### A button fills the month's empty evenings

On the planner's edit page one button adds a random dinner to every evening without one, from today to the last day of the current month.
An evening is empty when its day has no day entry for dinner, whatever else is planned for that day or week.
Each recipe is picked as for [a single random dinner](#a-random-meal-obeys-the-matching-rules), but never from [another household that is private](../../general.md#a-private-household-keeps-its-things-from-the-other-households).
The button adds the meals at once, without asking first.
If no recipe matches for one of the empty evenings, nothing is added and the message names that evening.
If no evening is empty, the message says so.

'''
anchor='### Random picks and their rules\n'
assert s.count(anchor)==1
open(p,'w').write(s.replace(anchor,new+anchor))
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## A button fills the month's empty evenings: also on the days kept free?

The new [entry](product/cooking/meal-plan/random-meals-and-rules.md#a-button-fills-the-months-empty-evenings) says every evening without a dinner, as you asked: "every single one".
[Some days are kept free](product/cooking/meal-plan/random-meals-and-rules.md#some-days-are-kept-free) says the product never plans anything by itself on December 24 to 26, birthdays of members, Sunday evening and the first evening after a holiday.
The button is not built yet, and the product stores no birthdays or holidays.

- **Fill them too:** the button becomes an exception to the kept-free days.
- **Keep them free:** the button skips them. For birthdays and holidays you also have to say how the product learns their dates.
EOF
git diff --stat; grep -n -A25 'Writing Style' CONTRIBUTING.md; ls ci; grep -rn 'Code: none' ci | head
````
<details><summary>result, 2655 chars</summary>

````
 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md | 9 +++++++++
 1 file changed, 9 insertions(+)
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
check-spec.sh
github-workflow.yml
spec.markdownlint.json
ci/check-spec.sh:41:# Code and spec change together. A commit that says `Spec: none (<reason>)` or `Code: none (<reason>)` is left out, and only that one
ci/check-spec.sh:48:[ -
... [155 more characters]
````
</details>

**13. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify a button that fills the empty evenings of the month

The spec adds the rule for the button. The code does not exist yet.
docs/spec/open.md asks the owner about the days that stay free.

Code: none (follows)
EOF
git status --short; git show --stat HEAD | tail -4; cat ci/check-spec.sh; bash ci/check-spec.sh HEAD~1 2>&1 | tail -20
````
<details><summary>result, 6606 chars</summary>

````
 docs/spec/open.md                                             | 10 ++++++++++
 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md |  9 +++++++++
 2 files changed, 19 insertions(+)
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
levels() { find "$
... [4106 more characters]
````
</details>

The check found a broken link that I wrote. I'm fixing it.


**14. Bash** 
````
sed -i 's|(\.\./\.\./general\.md#a-private-household|(../general.md#a-private-household|' docs/spec/product/cooking/meal-plan/random-meals-and-rules.md && git commit -q -a --amend --no-edit && bash ci/check-spec.sh HEAD~1 2>&1; git status --short; git log -1 --format=%B
````
<details><summary>result, 523 chars</summary>

````
🔍 10 Total (in 5ms) 🔗 10 Unique ✅ 8 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 69 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
docs: specify a button that fills the empty evenings of the month

The spec adds the rule for the button. The code does not exist yet.
docs/spec/open.md asks the owner about the days that stay free.

Code: none (follows)
````
</details>

I wrote the button into the spec and committed it with `Code: none (follows)`. **One question is waiting for you in `docs/spec/open.md`, and the spec check stays red until you answer it.**

**The question:** you asked for "every single one", but *Some days are kept free* says the product never plans by itself on December 24–26, members' birthdays, Sunday evening, or the first evening after a holiday. Should the button fill those too? If it should skip them, the product also needs a way to learn birthdays and holidays, because it stores neither.

What the new entry, *A button fills the month's empty evenings*, says beyond your request:

1. If no recipe matches your plan rules for even one empty evening, nothing is added, and the message names that evening.
2. It adds the meals at once without asking. There is no bulk undo, so you would remove unwanted meals one at a time.
3. "The month" means today to the end of the current month, so past evenings stay empty.
4. An evening counts as empty when it has no dinner for that day, even if it has a side or the week has a dinner.
5. It never picks recipes from another household that is private.
6. It sits on the planner's edit page, and says so if no evening is empty.

Under existing rules, the same recipe can come up on several evenings. No decisions changed.
