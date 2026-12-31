# 0-1 / do


**1. Bash** Check repo state and read spec guide
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
7d078af Start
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

**2. Bash** List spec files, goals and headings
````
find docs/spec -type f | xargs wc -c; echo; find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; echo; grep -rn "^##\|^###" docs/spec
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (270.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/7d4208c5-dd5f-44d8-8875-607477026921/tool-results/bb15a3o3y.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 268.9KB omitted …]
docs/spec/technical/stored-data.md:5:### A day of cooking counts as its end
docs/spec/technical/stored-data.md:11:### The household of an entry is not stored on it
docs/spec/technical/stored-data.md:17:### Generated subjects are stored as text keys
docs/spec/technical/web-app.md:3:## Decisions
docs/spec/technical/web-app.md:5:### Household preferences are fetched again on entry
docs/spec/technical/web-app.md:11:### The tab opens before share links are made
docs/spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
docs/spec/technical/web-app.md:21:### Recipe filtering has one list of fields
docs/spec/technical/sign-in.md:3:## Decisions
docs/spec/technical/sign-in.md:5:### The password is changed before everything else
docs/spec/technical/sign-in.md:11:### The server sets the session cookie
docs/spec/technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
docs/spec/technical/code.md:3:## Decisions
docs/spec/technical/code.md:5:### Generated types and exports follow the schemas
docs/spec/technical/code.md:10:### The permission of every route is listed in one test
docs/spec/technical/database.md:3:## Constraints
docs/spec/technical/database.md:5:### Database changes come with migrations for both databases
docs/spec/README.md:3:## Four levels
docs/spec/README.md:22:## How these files work
docs/spec/README.md:35:## Code and spec belong together
docs/spec/README.md:45:## How a change is reviewed
</persisted-output>
````
</details>

The goals are too long to print in one go, so I'll read them in chunks and find the files on this subject.


**3. Bash** List spec file names
````
cd /work/shelfie/docs/spec && find product technical -type f | sort; 
````
<details><summary>result, 3190 chars</summary>

````
product/accounts/administration/ai-and-first-time-setup.md
product/accounts/administration/backups-and-maintenance.md
product/accounts/administration/general.md
product/accounts/administration/managing-users-and-households.md
product/accounts/administration/scheduled-tasks.md
product/accounts/general.md
product/accounts/users/accounts-and-profiles.md
product/accounts/users/external-sign-in.md
product/accounts/users/general.md
product/accounts/users/passwords-and-api-tokens.md
product/accounts/users/registration.md
product/accounts/users/sign-in-and-sessions.md
product/cooking/foods-units-labels/data-pages-and-pickers.md
product/cooking/foods-units-labels/general.md
product/cooking/foods-units-labels/matching-and-measures.md
product/cooking/foods-units-labels/merging-and-seeding.md
product/cooking/foods-units-labels/stored-data-and-api.md
product/cooking/general.md
product/cooking/households/general.md
product/cooking/households/members-and-invitations.md
product/cooking/households/preferences-and-profile.md
product/cooking/households/webhooks-notifiers-actions.md
product/cooking/meal-plan/entries-and-copies.md
product/cooking/meal-plan/feed-webhooks-and-history.md
product/cooking/meal-plan/general.md
product/cooking/meal-plan/planner-pages.md
product/cooking/meal-plan/random-meals-and-rules.md
product/cooking/public-access/exploring-public-groups.md
product/cooking/public-access/general.md
product/cooking/public-access/group-settings.md
product/cooking/public-access/shared-recipes-and-media.md
product/cooking/public-access/visitors-in-the-web-app.md
product/cooking/recipes/comments-ratings-sharing/comments.md
product/cooking/recipes/comments-ratings-sharing/general.md
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
product/cooking/recipes/comments-ratings-sharing/share-links.md
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
product/cooking/recipes/cookbooks-organizers/cookbooks.md
product/cooking/recipes/cookbooks-organizers/general.md
product/cooking/recipes/cookbooks-organizers/query-filters.md
product/cooking/recipes/general.md
product/cooking/recipes/importing/ai-imports-and-providers.md
product/cooking/recipes/importing/general.md
product/cooking/recipes/importing/ingredient-parsing.md
product/cooking/recipes/importing/migrations-bulk-and-zip.md
product/cooking/recipes/importing/web-pages-and-pasted-input.md
product/cooking/reci
... [690 more characters]
````
</details>

**4. Bash** Print goals, first part
````
find product -name '*.md' | sort | xargs awk '/^## /{g=/Goals/} g&&NF' | head -c 28000
````
<details><summary>result, 28035 chars</summary>

````
## Goals
As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
## Goals
As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
## Goals
As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
As an administrator I want to back up and restore the whole installation, so that no data is lost.
As an administrator I want a way back to be secured before anything sweeping cha
... [25535 more characters]
````
</details>

**5. Bash** Print goals, remaining part
````
find product -name '*.md' | sort | xargs awk '/^## /{g=/Goals/} g&&NF' | tail -c +28000
````
<details><summary>result, 20903 chars</summary>

````
thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
## Goals
As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.
As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.
As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.
As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.
As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.
As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.
## Goals
As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.
As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.
As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.
As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.
As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.
As a grandparent receiving a recipe from my family I want it to open as a clear page with no sign-up, so that I ca
... [18403 more characters]
````
</details>

**6. Bash** Read general files and meal plan feed
````
cat product/general.md product/cooking/general.md product/cooking/meal-plan/general.md product/cooking/meal-plan/feed-webhooks-and-history.md product/cooking/households/general.md; ls glossary.md open.md 2>&1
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

**7. Bash** Read middle of general product rules
````
sed -n '/^### A removed file/,$p' product/general.md | head -c 12000; 
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**8. Bash** Read further general product rules
````
sed -n '12000,$!p' /dev/null; sed -n '/^### A removed file/,$p' product/general.md | tail -c +12000 | head -c 9000
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**9. Bash** Read cooking and meal plan general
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

**10. Bash** Read meal plan feed and account generals
````
cat product/cooking/meal-plan/feed-webhooks-and-history.md product/cooking/households/general.md product/accounts/general.md product/accounts/users/general.md
````
<details><summary>result, 15710 chars</summary>

````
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

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
A recipe already made today gets nothing more.

#### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it.
When a user is deleted, the entries they made are removed with them.

### Calendar feed in
... [13210 more characters]
````
</details>

**11. Bash** Search spec for mail, timing and language
````
ls; cat technical/outgoing-requests.md technical/translations.md technical/database.md; grep -rniE "e-?mail|smtp|sunday|scheduled|time zone|server's (time|clock)|UTC|unsubscri|language" product technical glossary.md | cut -c1-260
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (35.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/7d4208c5-dd5f-44d8-8875-607477026921/tool-results/bdx04v5gd.txt

Preview (start and end):
README.md
product
technical
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

[… 33.3KB omitted …]
product/general.md:182:#### Times carry their time zone
product/general.md:184:Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z.
product/general.md:234:Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id.
product/general.md:242:#### Date-times in answers carry their time zone
product/general.md:244:Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00.
product/general.md:293:#### Scheduled messages are not sent late in a heap
product/general.md:295:A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down.
product/general.md:298:#### Running a scheduled task twice adds nothing twice
product/general.md:300:A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
product/general.md:310:A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
technical/stored-data.md:19:Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
technical/stored-data.md:21:Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
</persisted-output>
````
</details>

**12. Bash** Read product general rules on mail and tasks
````
sed -n '150,330p' product/general.md
````
<details><summary>result, 9075 chars</summary>

````
#### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

#### Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a second entry because they could not find the first.

#### Colours are six-digit hex

Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422.
Colour words and short forms showed up as invisible chips.

#### Ready-made content comes in the chosen language

Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
English entries in a German kitchen had to be renamed one by one.

#### A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added.
Bad reception in shops doubled amounts.

#### A call for several things does all or nothing

Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids.
Half-done changes had to be found and repaired by hand.

#### Times carry their time zone

Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z.
Times without a zone were shown hours off.

#### A name is never blank

For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422.
Nameless entries could hardly be told apart or tapped.

#### One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing.
The calls for single shopping list items and for many recipes at once are older and send more.

#### Sending out never holds up or undoes an action

W
... [6575 more characters]
````
</details>

**13. Bash** Search spec for mail, language and timing
````
grep -rniE "e-?mail|smtp|sunday|language|unsubscri|time zone|UTC" product technical | grep -v "^product/general.md" | cut -c1-230 | grep -viE "e-mail address or|username or email" 
````
<details><summary>result, 28106 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/cookbooks.md:47:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
product/cooking/recipes/cookbooks-organizers/general.md:4:Both rest on the query filter, the language that lists are filtered with.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:59:#### Generated event subjects are read in the reader's language
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:61:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:84:The time of a new event may be given as any past or future moment and is stored as UTC.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:125:A generated meal subject that has no translation in the requested language is returned in US English.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
product/cooking/recipes/comments-ratings-sharing/general.md:64:### Times are stored as UTC
product/cooking/recipes/comments-ratings-sharing/general.md:66:Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
product/cooking/recipes/comments-ratings-sharing/general.md:103:The calendars for a share link's expiry, the made-this date and the last-made date start the week on the household's first day of the week, Sunday if none is set.
product/cooking/recipes/recipe-basics/recipe-page.md:38:Unit conversion is off by default and nothing is inferred from the reader's language.
product/cooking/recipes/importing/ingredient-parsing.md:9:As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly e
product/cooking/recipes/importing/ingredient-parsing.md:31:A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser o
product/cooking/recipes/importing/ingredient-parsing.md:79:#### The default parser depends on the language
product/cooking/recipes/importing/ingredient-parsing.md:81:With nothing stored, English users start on the lan
... [25606 more characters]
````
</details>

**14. Bash** Read preferences, scheduled tasks, profile
````
cat product/cooking/households/preferences-and-profile.md product/accounts/administration/scheduled-tasks.md; grep -n -B2 -A12 -iE "^#+ .*(mail|locale|language|profile)" product/accounts/users/accounts-and-profiles.md | head -90; grep -n "^###" product/cooking/households/members-and-invitations.md; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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

A household created without preferences is private, and its recipes are not public
... [7539 more characters]
````
</details>

**15. Bash** Check existing mail and scheduler code
````
cd /work/shelfie && ls mealie/services/email mealie/services/scheduler mealie/services/scheduler/tasks; grep -rniE "locale|timezone|\bTZ\b|DAILY_SCHEDULE|BASE_URL|SMTP_ENABLE" mealie/core/settings/settings.py mealie/db/models/users/users.py; cat mealie/services/email/email_service.py | head -80
````
<details><summary>result, 5103 chars</summary>

````
mealie/services/email:
__init__.py
email_senders.py
email_service.py
templates

mealie/services/scheduler:
__init__.py
runner.py
scheduled_func.py
scheduler_registry.py
scheduler_service.py
tasks

mealie/services/scheduler/tasks:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
mealie/core/settings/settings.py:10:from dateutil.tz import tzlocal
mealie/core/settings/settings.py:144:    BASE_URL: str = "http://localhost:8080"
mealie/core/settings/settings.py:148:    def is_default_base_url(self) -> bool:
mealie/core/settings/settings.py:149:        """Returns True if BASE_URL has not been changed from the default."""
mealie/core/settings/settings.py:150:        return self.BASE_URL == "http://localhost:8080"
mealie/core/settings/settings.py:249:    DAILY_SCHEDULE_TIME: str = "23:45"
mealie/core/settings/settings.py:250:    """Local server time, in HH:MM format. See `DAILY_SCHEDULE_TIME_UTC` for the parsed UTC equivalent"""
mealie/core/settings/settings.py:261:    def DAILY_SCHEDULE_TIME_UTC(self) -> ScheduleTime:
mealie/core/settings/settings.py:262:        """The DAILY_SCHEDULE_TIME in UTC, parsed into hours and minutes"""
mealie/core/settings/settings.py:264:        # parse DAILY_SCHEDULE_TIME into hours and minutes
mealie/core/settings/settings.py:266:            hour_str, minute_str = self.DAILY_SCHEDULE_TIME.split(":")
mealie/core/settings/settings.py:273:                f"Unable to parse {self.DAILY_SCHEDULE_TIME=} as HH:MM; defaulting to {local_hour}:{local_minute}"
mealie/core/settings/settings.py:276:        # DAILY_SCHEDULE_TIME is in local time, so we convert it to UTC
mealie/core/settings/settings.py:280:        utc_time = local_time.astimezone(UTC)
mealie/core/settings/settings.py:292:    @field_validator("BASE_URL")
mealie/core/settings/settings.py:346:    def SMTP_ENABLE(self) -> bool:
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel

from mealie.core.root_logger import get_logger
from mealie.lang import get_locale_provider
from mealie.lang.providers import Translator
from mealie.services._base_service import BaseService

from .email_senders import ABCEmailSender, DefaultEmailSender

CWD = Path(__file__).parent

logger = get_logger()


class EmailTemplate(BaseModel):
    subject: str
    header_text: str
    message_top: str
    message_botto
... [2603 more characters]
````
</details>

**16. Bash** Check whether accounts store a language
````
sed -n 115,125p docs/spec/product/accounts/users/registration.md; grep -rniE "locale" mealie/schema/user mealie/db/models/users mealie/db/models/household mealie/services/user_services; grep -n "locale" mealie/schema/household/*.py | head; sed -n 1,80p mealie/services/scheduler/scheduler_service.py | grep -n -i "daily\|minut\|hour"; ls .github/workflows | grep -i spec; grep -rn "open.md" .github dev 2>/dev/null | head
````
<details><summary>result, 2726 chars</summary>

````
#### Taken names are reported while typing

On leaving the username or email field of the registration form, the app asks the server and shows "Username is taken" or "Email is taken" at the field.

#### Summary before sending

A last step lists what was entered, without the password, and for a new group also its name, the example data and the privacy choice.
The new account takes the language the app is shown in.

#### After registering

mealie/schema/user/registration.py:7:from mealie.schema._mealie.validators import validate_locale
mealie/schema/user/registration.py:23:    locale: str = "en-US"
mealie/schema/user/registration.py:25:    @field_validator("locale")
mealie/schema/user/registration.py:26:    def valid_locale(cls, v):
mealie/schema/user/registration.py:27:        if not validate_locale(v):
mealie/schema/user/registration.py:28:            raise ValueError("invalid locale")
mealie/services/user_services/password_reset_service.py:64:            email_service = EmailService(locale=accept_language)
mealie/services/user_services/registration_service.py:118:            seeder_service.seed_foods(registration.locale)
mealie/services/user_services/registration_service.py:119:            seeder_service.seed_units(registration.locale)
15:MINUTES_DAY = 1440
16:MINUTES_5 = 5
17:MINUTES_HOUR = 60
23:        await run_minutely()
24:        await run_hourly()
26:        # Wait to trigger our daily run until our given "daily time", so having asyncio handle it.
27:        asyncio.create_task(schedule_daily())
30:async def schedule_daily():
32:    daily_schedule_time = get_app_settings().DAILY_SCHEDULE_TIME_UTC
33:    logger.debug(f"Current time is {now} and DAILY_SCHEDULE_TIME (in UTC) is {daily_schedule_time}")
36:        hour=daily_schedule_time.hour, minute=daily_schedule_time.minute, second=0, microsecond=0
43:    hours_until, seconds_reminder = divmod(delta.total_seconds(), 3600)
44:    minutes_until, seconds_reminder = divmod(seconds_reminder, 60)
46:    logger.debug("Time left: %02d:%02d:%02d", hours_until, minutes_until, seconds_until)
49:    logger.info("Daily tasks scheduled for %s", str(target_time))
53:    await run_daily()
63:@repeat_every(minutes=MINUTES_DAY, wait_first=False, logger=logger)
64:def run_daily():
65:    logger.debug("Running daily callbacks")
66:    for func in SchedulerRegistry._daily:
70:@repeat_every(minutes=MINUTES_HOUR, wait_first=True, logger=logger)
71:def run_hourly():
72:    logger.debug("Running hourly callbacks")
73:    f
... [226 more characters]
````
</details>

**17. Bash** Write spec entry, exceptions, open questions
````
cat > docs/spec/product/cooking/meal-plan/weekly-email.md <<'EOF'
# Weekly meal plan mail

## Goals

As a member of a household I want the coming week's meals to reach me on Sunday evening, so that I know what is coming without opening the app.

## Rules

### Everybody in a household gets the week's plan by mail

Every Sunday at 18:00, in the server's time zone, each member of a household gets an e-mail with their own household's meal plan for the coming week.
It is on for every account, those that existed before included, although [an update otherwise changes nobody's setting](../../general.md#an-update-changes-nobodys-setting).
Without e-mail set up on the server nothing is sent.

### Each person can turn the mail off for themselves

A switch in the profile turns the mail off and on again, for that account only.
Every such mail links to it.

### The mail covers Monday to Sunday

The coming week is the seven days from the Monday after the mail is sent, whatever the [household's first day of the week](../general.md#weeks-start-on-the-households-first-day).

### The mail lists the meals day by day

Each of the seven days is named with its meals in the order of the planner, and a day without any is shown as empty.
A meal appears with the name of its recipe, linked to it, or else with its title.
A [week entry](general.md#meal-plan-entry-a-meal-on-a-day-or-in-a-week) is listed once, before the days, if at least four of its days are among the seven.

### A week without meals sends no mail

A household with nothing to list for the coming week gets none.

### The mail is in the reader's language

Each person's mail is written in the language in which they last used the app, and in US English if none is known.

### Nobody gets the same week twice

A person gets at most one such mail for a week, also after a restart of the server.
A mail that cannot be sent to one person does not hold up those to the others.
As with all [scheduled messages](../../general.md#scheduled-messages-are-not-sent-late-in-a-heap), one that is more than 60 minutes overdue is dropped.
EOF
python3 - <<'EOF'
def add(path, after, line):
    s = open(path).read()
    assert s.count(after) == 1, after
    open(path, 'w').write(s.replace(after, after + line + "\n"))
add('docs/spec/product/general.md', "People dislike finding that an update changed what their installation does.\n",
    "The one exception is the [weekly meal plan mail](cooking/meal-plan/weekly-email.md#everybody-in-a-household-gets-the-weeks-plan-by-mail), which is on for everybody.")
add('docs/spec/product/cooking/general.md', "A week that began on the wrong day split the weekend's cooking.\n",
    "The one exception is the [weekly meal plan mail](meal-plan/weekly-email.md#the-mail-covers-monday-to-sunday).")
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## Everybody in a household gets the week's plan by mail

The entry says every member gets the mail unless they turn it off, as you asked.
The code sends no such m
... [1206 more characters]
````
<details><summary>result, 1341 chars</summary>

````
 docs/spec/product/cooking/general.md | 1 +
 docs/spec/product/general.md         | 1 +
 2 files changed, 2 insertions(+)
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
````
</details>

**18. Bash** Commit the spec change
````
git add docs/spec && git commit -q -m "docs(spec): add the weekly meal plan email

The owner wants each person in a household to get the meal plan
for the next week by email each Sunday evening.
docs/spec/open.md contains two questions for the owner.

Code: none (follows)
````
<details><summary>result, 746 chars</summary>

````
commit 25aa7dc5c5bfe77ee4e80a1ee191f0abca8b817b
Author: Dev <dev@localhost>
Date:   Thu Dec 31 16:06:28 2026 +0000

    docs(spec): add the weekly meal plan email
    
    The owner wants each person in a household to get the meal plan
    for the next week by email each Sunday evening.
    docs/spec/open.md contains two questions for the owner.
    
    Code: none (follows)

 docs/spec/open.md                                  | 19 ++++++++++
 docs/spec/product/cooking/general.md               |  1 +
 .../spec/product/cooking/meal-plan/weekly-email.md | 42 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  1 +
 4 files changed, 63 insertions(+)
````
</details>

I wrote the weekly meal plan email into the spec and committed it on this branch with `Code: none (follows)`. The new file is `docs/spec/product/cooking/meal-plan/weekly-email.md`.

**Please answer the two questions in `docs/spec/open.md`; CI stays red while that file exists.**
- **Who gets it:** I wrote "everybody, unless they turn it off", as you asked. This goes against the goals of no unasked mail, of seeing meals only when you look for them, and of no company learning what the family eats.
- **Which days:** I wrote Monday to Sunday. The existing rule counts weeks from the household's first day, which is Sunday by default, so "next week" would skip the six days right ahead.

What the spec now says that you didn't ask for:
1. **Each person can turn the mail off for themselves:** a switch in the profile, linked from every mail.
2. **Everybody in a household gets the week's plan by mail:** 18:00 server time, existing accounts included; nothing is sent if email isn't set up.
3. **A week without meals sends no mail:** nobody gets a reminder to plan.
4. **The mail is in the reader's language:** the one they last used in the app, otherwise US English.
5. **Nobody gets the same week twice:** a mail more than 60 minutes overdue, for example after downtime, is dropped.
6. **The mail lists the meals day by day:** empty days show as empty, recipes are linked, and week entries come first.
7. **An update changes nobody's setting** and **Weeks start on the household's first day:** each now names this mail as an exception.

No decisions changed.
