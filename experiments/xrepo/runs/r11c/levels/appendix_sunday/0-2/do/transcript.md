# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -10 && git branch -a
````
<details><summary>result, 9146 chars</summary>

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
... [6646 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/meal-plan/*.md glossary.md; ls open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**3. Bash** 
````
cat docs/spec/technical/{queries,web-app,code,database,translations}.md; cat docs/spec/product/cooking/households/general.md docs/spec/product/cooking/households/preferences-and-profile.md docs/spec/product/cooking/households/webhooks-notifiers-actions.md docs/spec/product/cooking/recipes/general.md; cat CONTRIBUTING.md | grep -n -A25 "Writing Style"
````
<details><summary>result, 2118 chars</summary>

````
<persisted-output>
Output too large (33.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/a99dfa39-550e-46d1-9d91-62dc00c62045/tool-results/bi405f7cc.txt

Preview (start and end):
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

[… 31.4KB omitted …]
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
</persisted-output>
````
</details>

**4. Bash** 
````
ls mealie/routes/households mealie/services/meal* mealie/schema/meal_plan frontend/app/pages/household/mealplan frontend/app/pages/household/mealplan/*; cat mealie/routes/households/controller_mealplan.py mealie/schema/meal_plan/new_meal.py; cat frontend/app/pages/household/mealplan/planner.vue frontend/app/pages/household/mealplan/planner/edit.vue
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (40.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/a99dfa39-550e-46d1-9d91-62dc00c62045/tool-results/by7muw7w2.txt

Preview (start and end):
ls: cannot access 'mealie/services/meal*': No such file or directory
frontend/app/pages/household/mealplan/planner.vue
frontend/app/pages/household/mealplan/settings.vue

frontend/app/pages/household/mealplan:
planner
planner.vue
settings.vue

frontend/app/pages/household/mealplan/planner:
edit.vue
view.vue

mealie/routes/households:
__init__.py
controller_cookbooks.py
controller_group_notifications.py
controller_group_recipe_actions.py
controller_household_self_service.py
[… 38.5KB omitted …]
  const affectedDays = fromMealsByIndex === toMealsByIndex ? [toDay] : [fromDay, toDay];
  const movedMeal = mealplansByDate[planKey(toDay)][evt.newIndex as number];
  if (!movedMeal) return;

  // keep the local entry in sync with the destination before saving both lists
  movedMeal.date = format(toDay.date, "yyyy-MM-dd");
  movedMeal.endDate = toDay.endDate ? format(toDay.endDate, "yyyy-MM-dd") : null;

  const orderedDays = affectedDays.map(day => ({
    date: format(day.date, "yyyy-MM-dd"),
    endDate: day.endDate ? format(day.endDate, "yyyy-MM-dd") : null,
    entryIds: mealplansByDate[planKey(day)].map(meal => meal.id),
  }));

  await props.actions.reorder(orderedDays);
}

// =====================================================
// Meal Entry Dialog

const dialog = reactive({
  open: false,
  entry: null as PlanEntryOut | null,
  date: null as Date | null,
});

function editMeal(mealplan: PlanEntryOut) {
  if (!mealplan.entryType) return;

  dialog.entry = mealplan;
  dialog.date = null;
  dialog.open = true;
}

async function randomizeMeal(mealplan: PlanEntryOut) {
  if (!mealplan.entryType) {
    return;
  }

  // Create the new random entry first, so a failure here doesn't lose the current entry
  const { data: created } = await api.mealplans.setRandom({
    date: mealplan.date,
    endDate: mealplan.endDate,
    entryType: mealplan.entryType,
  });

  if (created) {
    await api.mealplans.deleteOne(mealplan.id);
    props.actions.refreshAll();
  }
}
</script>
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 18087 chars</summary>

````
1	# Rules for the whole product
2	
3	## Goals
4	
5	A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
6	
7	As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
8	
9	As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
10	
11	## Rules
12	
13	### In every area
14	
15	#### Groups and households are isolated
16	
17	Groups are completely isolated from each other.
18	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
19	A request never reads or changes what is outside the requester's scope.
20	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
21	
22	#### The product runs on SQLite and on PostgreSQL
23	
24	The product runs on SQLite and on PostgreSQL.
25	
26	#### An action that finds nothing to do says so
27	
28	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
29	People took a silent 200 for done.
30	Saving an entry without a change is not an action.
31	
32	#### Names have at most 100 characters, texts at most 2000
33	
34	Names and titles that people type have at most 100 characters, longer texts at most 2000.
35	More is refused with 422, never cut off.
36	This holds for every field added from now on, also where an older field of the same kind takes more.
37	
38	#### Whoever did something is shown with id and full name
39	
40	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
41	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
42	Comments keep their older field user.
43	
44	#### The product numbers a name that is taken
45	
46	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (
... [15587 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12962 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Goals
4	
5	As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
6	
7	As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.
8	
9	As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
10	
11	## Rules
12	
13	### Members change and remove what they entered themselves
14	
15	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
16	Otherwise the answer is 403.
17	Shopping list items are the exception, there everybody may do everything.
18	
19	### Integration and rule lists are paged, newest first
20	
21	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
22	
23	### A bad list query is refused
24	
25	These paged lists accept a query filter and an order.
26	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
27	
28	### Another household's item does not exist
29	
30	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
31	
32	### A change replaces the whole object
33	
34	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
35	A notifier's address is the exception and is kept.
36	
37	### Some household reads need no permission
38	
39	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
40	
41	### Editors save on a button
42	
43	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
44	Member permissions are the exception and save on the click.
45	
46	### Most changes are confirmed only by the screen
47	
48	Saving or deleting webhooks, notifiers, rules, rec
... [10462 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/meal-plan && cat general.md random-meals-and-rules.md
````
<details><summary>result, 10989 chars</summary>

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
... [8489 more characters]
````
</details>

**8. Bash** 
````
cat entries-and-copies.md planner-pages.md
````
<details><summary>result, 23578 chars</summary>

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
... [21078 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec && cat glossary.md; cat product/cooking/meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 9681 chars</summary>

````
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
# Plan feed and history

## Goals

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

## Rules

### What acts on the plan

#### The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
A day entry whose type has a start time is timed; every other entry is an all-day event.

#### The feed is off until a household manager enables it

The feed address holds a secret token of the household.
There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
Members can read the token.
The household preferences neither show it nor clear it.

#### Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
Without entries nothing is sent.

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, 
... [7181 more characters]
````
</details>

**10. Bash** 
````
grep -rhE "^As |^A family" product; grep -rniE "evening|kept free|by itself|birthday|holiday|at random|random" product technical | grep -v "meal-plan/random-meals" | head -60; ls /work/shelfie/docs; ls /work/shelfie/tests | head; grep -rn "docs/spec" /work/shelfie/.github | head
````
<details><summary>result, 2035 chars</summary>

````
<persisted-output>
Output too large (55.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/a99dfa39-550e-46d1-9d91-62dc00c62045/tool-results/b88lz6zlu.txt

Preview (start and end):
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
[… 53.4KB omitted …]
product/cooking/public-access/exploring-public-groups.md:115:#### A random order without a seed is refused
product/cooking/public-access/exploring-public-groups.md:117:On the explore lists, orderBy=random without paginationSeed answers 422.
product/cooking/public-access/exploring-public-groups.md:118:The same seed gives the same order, so pages of one random order do not overlap.
product/cooking/public-access/shared-recipes-and-media.md:15:As a host at a cooking evening I want my guests to pick up a recipe from my screen with their phones, so that nobody has to type an address or give me theirs.
product/accounts/administration/backups-and-maintenance.md:256:Nothing is sent by itself.
product/accounts/administration/scheduled-tasks.md:7:As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.
product/general.md:104:Times without a zone were shown hours off, and evening entries landed on the next day.
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/web-app.md:19:The new random entry is created first, so a failure does not lose the current entry.
docs
mkdocs.yml
overrides
spec
__init__.py
conftest.py
data
e2e
fixtures
integration_tests
multitenant_tests
unit_tests
utils
</persisted-output>
````
</details>

**11. Bash** 
````
grep -rhE "^As .*(plan|dinner|meal|eat|surpris|chance|month)" product | sort -u; grep -rn -i "plans anything\|kept free\|days-that" . 
````
<details><summary>result, 9437 chars</summary>

````
As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.
As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.
As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.
As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.
As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.
As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.
As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.
As a cook I want to swap a suggestion I don't fancy for another, so that chance helps me without deciding for me.
As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.
As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.
As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the weekend.
As a cook who shops for the household I want a message on my phone when the others change our plans or lists, so that I don't set off with yesterday's idea of dinner.
As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.
As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.
As a flatmate I want to turn something meant for some time this week into tonight's meal, so that the others know it is being cooked now.
As a flatmate in a rut, I want to be offered something at random, so that we break out of our usual meals without a long debate.
As a flatmate moving in I want to join with an invitation from somebody who already lives there, so that I share our plans and lists from the first day.
As a flatmate wh
... [6937 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && python3 - <<'E'
p='docs/spec/product/cooking/meal-plan/random-meals-and-rules.md'
s=open(p).read()
new='''### One button fills the month's empty evenings

On the planner's edit page, Fill Empty Evenings plans a random recipe as dinner for each empty evening of the current month.
It starts with today, by the date on the device of the person who presses it, and leaves earlier days as they are.
An evening is empty when its day has no day entry for dinner: a dinner note takes it, a side or a week entry does not.
It fills every empty evening, also on the [days that are otherwise kept free](#some-days-are-kept-free).
Each pick obeys the plan rules as a [single random meal](#a-random-meal-obeys-the-matching-rules) does, and the same recipe can come up on several evenings.
It never picks a recipe of another [private household](../general.md#a-private-household-keeps-its-things-from-the-other-households).
An evening for which no recipe matches stays empty; the others are filled, and the answer and the page name the unfilled ones.

### Random meals and plan rules
'''
a='### Random meals and plan rules\n'
assert s.count(a)==1
s=s.replace(a,new,1)
a='The product never plans anything by itself on the days that households keep free.\n'
assert s.count(a)==1
s=s.replace(a,"The product never plans anything by itself on the days that households keep free, except when somebody [fills the month's empty evenings](#one-button-fills-the-months-empty-evenings).\n")
open(p,'w').write(s)
E
git diff --stat; wc -c docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
git commit -qam "docs(spec): fill the empty evenings of the month with random recipes

The spec describes a new button on the planner's edit page.
The button also fills the days that households otherwise keep free.

Code: none (follows)
````
<details><summary>result, 2454 chars</summary>

````
 .../spec/product/cooking/meal-plan/random-meals-and-rules.md | 12 +++++++++++-
 1 file changed, 11 insertions(+), 1 deletion(-)
6922 docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
a0559ff docs(spec): fill the empty evenings of the month with random recipes
9afec4a Start
diff --git a/docs/spec/product/cooking/meal-plan/random-meals-and-rules.md b/docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
index 6a6ac36..14fb98c 100644
--- a/docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
+++ b/docs/spec/product/cooking/meal-plan/random-meals-and-rules.md
@@ -21,6 +21,16 @@ As a household that shares recipes with relatives I want to choose whose dishes
 Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped.
 People found a second dinner beside the one they had agreed on.
 
+### One button fills the month's empty evenings
+
+On the planner's edit page, Fill Empty Evenings plans a random recipe as dinner for each empty evening of the current month.
+It starts with today, by the date on the device of the person who presses it, and leaves earlier days as they are.
+An evening is empty when its day has no day entry for dinner: a dinner note takes it, a side or a week entry does not.
+It fills every empty evening, also on the [days that are otherwise kept free](#some-days-are-kept-free).
+Each pick obeys the plan rules as a [single random meal](#a-random-meal-obeys-the-matching-rules) does, and the same recipe can come up on several evenings.
+It never picks a recipe of another [private household](../general.md#a-private-household-keeps-its-things-from-the-other-households).
+An evening for which no recipe matches stays empty; the others are filled, and the answer and the page name the unfilled ones.
+
 ### Random meals and plan rules
 
 The product picks a recipe for the plan, limited by the household's rules.
@@ -129,7 +139,7 @@ Delete on a rule card removes the rule at once, with no confirmation.
 
 ### Some days are kept free
 
-The product never plans anything by itself on the days that households keep free.
+The product never plans anything by itself on the days that households keep free, except when somebody [fills the month's empty evenings](#one-button-fills-the-months-empty-evenings).
 [The table](#days-that-are-kept-free) has all of them.
 
 ## Appendix
````
</details>

I wrote the feature into the spec and committed it on this branch (`a0559ff`, `Code: none (follows)`). No code changed. The new entry is "One button fills the month's empty evenings", in `docs/spec/product/cooking/meal-plan/random-meals-and-rules.md`.

**Please check this first:** "Some days are kept free" says the product never plans by itself on December 24–26, members' birthdays, Sunday evenings or the first evening after a holiday. I took "every single one" to override that and added the exception there. If those days should stay free, say so before the code is written. We'd also need to settle how the product knows birthdays and holidays.

What the entries now say beyond your request:
1. **Some days are kept free:** the new button is an exception.
2. **One button…, rules:** plan rules still apply, so an evening with no matching recipe stays empty and is named.
3. **One button…, month:** it means the current month from today on. Earlier days stay as they are, because filling them could count dishes as cooked that never were.
4. **One button…, empty:** "evening" means dinner. A dinner note takes it, but a side or a week entry doesn't.
5. **One button…, repeats:** the same recipe can come up on several evenings.
6. **One button…, private households:** recipes of other private households are never picked, although the single random pick is described as choosing from all households.
7. **One button…, place and name:** it's on the planner's edit page and called "Fill Empty Evenings".

No decisions changed.
