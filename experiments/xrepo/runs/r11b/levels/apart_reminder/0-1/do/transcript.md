# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
f760d10 Start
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, o
... [4730 more characters]
````
</details>

**2. Bash** 
````
find docs/spec CONTRIBUTING.md -type f | xargs wc -c; grep -rnE '^#{1,4} ' docs/spec --include=*.md | grep -v README
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (230.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/11fedcf2-0861-47cf-b77e-68613366cca5/tool-results/bp6x80plv.txt

Preview (first 2KB):
 12457 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
  9489 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 11101 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 docs/spec/product/cooking/recipes/recipe-basics/general.md
  6432 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
  9290 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 docs/spec/product/cooking/recipes/importing/general.md
  2834 docs/spec/product/cooking/recipes/general.md
  7688 docs/spec/product/cooking/households/members-and-invitations.md
  7553 docs/spec/product/cooking/households/preferences-and-profile.md
 14730 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1042 docs/spec/product/cooking/households/general.md
  3485 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 13792 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -name '*.md' | grep -iE 'plan|mail|general|notif|webhook|preferen|member|glossary|open|households'; ls technical
````
<details><summary>result, 1372 chars</summary>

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
./stories/cooking/recipes/general.md
./stories/cooking/households.md
./stories/cooking/meal-plan.md
./stories/cooking/general.md
./stories/accounts/general.md
./stories/general.md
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

**4. Bash** 
````
cat product/general.md product/cooking/general.md product/cooking/meal-plan/general.md product/cooking/households/general.md
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (32.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/11fedcf2-0861-47cf-b77e-68613366cca5/tool-results/b2v000xqh.txt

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

**5. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/cooking/meal-plan.md stories/cooking/households.md; cat product/cooking/meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 17349 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: meal plan

## Goals

### All of it

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.

As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.

### Meal plan entries

As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.

As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.

As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.

As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.

As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.

As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.

### Plan feed and history

As a busy parent I want
... [14849 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/households/preferences-and-profile.md product/cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 22282 chars</summary>

````
# Household preferences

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

A household created without preferences is private, and its recipes are not public, when its group is private.
A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.

#### A private household is not shown to the public

Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
Members of the group still read its recipes.

#### A household can lock its recipes against edits from other households

While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes.
Without the lock they can change it, unless the recipe itself is locked.

#### New recipes take the household's recipe defaults

A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.

... [19782 more characters]
````
</details>

**7. Bash** 
````
cat glossary.md; grep -rniE 'e-?mail|smtp|time ?zone|server.s (local )?time|scheduled|once a day|daily|language' product technical stories --include=*.md | cut -c1-260
````
<details><summary>result, 2203 chars</summary>

````
<persisted-output>
Output too large (34.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/11fedcf2-0861-47cf-b77e-68613366cca5/tool-results/bkcrs1a0h.txt

Preview (first 2KB):
cat: glossary.md: No such file or directory
product/cooking/recipes/cookbooks-organizers/cookbooks.md:31:Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
product/cooking/recipes/cookbooks-organizers/general.md:4:Both rest on the query filter, the language that lists are filtered with.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:43:#### Generated event subjects are read in the reader's language
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:45:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:109:A generated meal subject that has no translation in the requested language is returned in US English.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:231:The subject is written in the app language of the person submitting.
product/cooking/recipes/comments-ratings-sharing/share-links.md:67:A daily task deletes all expired links.
product/cooking/recipes/comments-ratings-sharing/general.md:52:Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
product/cooking/recipes/comments-ratings-sharing/general.md:136:#### Daily removal of expired links
product/cooking/recipes/comments-ratings-sharing/general.md:138:Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
product/cooking/recipes/recipe-basics/recipe-page.md:22:Unit conversion is off by default and nothing is inferred from the reader's language.
product/cooking/recipes/importing/ingredient-parsing.md:17:A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
...
</persisted-output>
````
</details>

**8. Bash** 
````
cat product/general.md | tail -c +1800
````
<details><summary>result, 14516 chars</summary>

````
s never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

#### What the product picks for removal, it shows first

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

#### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

#### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

#### A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

#### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

#### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be rea
... [12016 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/general.md product/cooking/meal-plan/general.md product/cooking/households/general.md
````
<details><summary>result, 17301 chars</summary>

````
# Rules for cooking: recipes, meals and households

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

### Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

### A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

### A planned 
... [14801 more characters]
````
</details>

**10. Bash** 
````
grep -rniE 'e-?mail|smtp' product technical stories | cut -c1-220; grep -rniE "time ?zone|server.s (local )?time|TZ\b|DAILY_SCHEDULE|daily task" product technical | cut -c1-220
````
<details><summary>result, 17472 chars</summary>

````
product/cooking/households/members-and-invitations.md:110:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
product/cooking/households/members-and-invitations.md:158:#### The invite button needs an email address
product/cooking/households/members-and-invitations.md:160:The button that mails the link stays disabled until a valid email address is entered.
product/cooking/households/members-and-invitations.md:169:After mailing, a message says Email Sent or Error Sending Email and the dialog closes in both cases.
product/cooking/households/webhooks-notifiers-actions.md:188:The user signup event is raised only by registration, not when an administrator creates a user, and goes to the notifiers of the household joined; its data hol
product/cooking/public-access/group-settings.md:67:A queryFilter on the member list works on fields such as id, username, full name and household; one naming the e-mail address or administrator flag answers 400, so hidde
product/accounts/administration/backups-and-maintenance.md:58:### Maintenance, e-mail and system information
product/accounts/administration/backups-and-maintenance.md:60:Administrators look after the data directory, test the e-mail setup and see how the installation is configured.
product/accounts/administration/backups-and-maintenance.md:64:The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL are set up
product/accounts/administration/backups-and-maintenance.md:67:#### A test e-mail reports whether sending works
product/accounts/administration/backups-and-maintenance.md:69:An administrator sends a test e-mail to an address.
product/accounts/administration/backups-and-maintenance.md:70:The answer says whether it was sent, with the error text if sending failed; without configured SMTP nothing is sent and success is false.
product/accounts/administration/backups-and-maintenance.md:161:### About and e-mail calls
product/accounts/administration/backups-and-maintenance.md:163:The calls under /api/admin/about and /api/admin/email report configuration, version, totals and whether e-mail works.
product/accounts/administration/backups-and-maintenance.md:186:#### Asking whether e-mail is set up
product/accounts/administration/backups-and-maintenance.md:188:GET /api/admin/email answers only whether SMTP is configured; it does no
... [14972 more characters]
````
</details>

**11. Bash** 
````
cat technical/outgoing-requests.md; grep -nE '^#{2,4} ' technical/code.md technical/stored-data.md technical/translations.md technical/database.md; cat stories/accounts/general.md; grep -rnE '^#{3,4} ' product/accounts/users product/accounts/general.md; ls -R product/accounts
````
<details><summary>result, 17389 chars</summary>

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
technical/code.md:3:## Decisions
technical/code.md:5:### Generated types and exports follow the schemas
technical/code.md:10:### The permission of every route is listed in one test
technical/stored-data.md:3:## Decisions
technical/stored-data.md:5:### A day of cooking counts as its end
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/translations.md:3:## Constraints
technical/translations.md:5:### Only the en-US texts are edited by hand
technical/database.md:3:## Constraints
technical/database.md:5:### Database changes come with migrations for both databases
# Stories: accounts

## Goals

### All of it

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
product/accounts/users/passwords-and-api-tokens.md:5:### A password change ends sessions but not API tokens
product/accounts/users/passwords-and-api-tokens.md:12:### Sessions from before a password change are refused
product/accounts/users/passwords-and-api-tokens.md:17:### Reset mail is prepared after the answer
product/accounts/users/passwords-and-api-tokens.md:24:### API token calls
product/accounts/users/passwords-and-api-tokens.md:28:#### Creating an API token
product/accounts/users/passwords-and-api-tokens.md:33:#### API tok
... [14889 more characters]
````
</details>

I'm reading the spec rules that bind a new scheduled email (mail limits, scheduled tasks, time zones, meal plan), and writing the entry next.


**12. Bash** 
````
cat product/accounts/general.md product/accounts/administration/scheduled-tasks.md; sed -n 55,100p product/accounts/users/general.md; sed -n 95,130p product/cooking/households/members-and-invitations.md; sed -n 1,30p product/accounts/users/accounts-and-profiles.md; cat technical/stored-data.md; ls product/cooking/meal-plan; grep -n -A6 'Repeated\|mail' product/accounts/users/passwords-and-api-tokens.md | head -30
````
<details><summary>result, 8632 chars</summary>

````
# Rules for accounts and administration

## Rules

### At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

### A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

### The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
Administrators reset passwords for people whose real problem was a lock or an external sign-in.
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
After a daylight saving change the daily tasks 
... [6132 more characters]
````
</details>

**13. Bash** 
````
grep -n -iB1 -A3 'week entr\|week entry' product/cooking/meal-plan/planner-pages.md product/cooking/meal-plan/entries-and-copies.md | head -60; grep -rn -A3 'Demo\b\|IS_DEMO' product/accounts/administration | head; tail -20 ../../CONTRIBUTING.md; sed -n '/Writing Style/,+20p' ../../CONTRIBUTING.md
````
<details><summary>result, 7559 chars</summary>

````
product/cooking/meal-plan/entries-and-copies.md-23-
product/cooking/meal-plan/entries-and-copies.md:24:### Week entries are opt-in for API clients
product/cooking/meal-plan/entries-and-copies.md-25-
product/cooking/meal-plan/entries-and-copies.md:26:A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.
product/cooking/meal-plan/entries-and-copies.md-27-
product/cooking/meal-plan/entries-and-copies.md-28-Why: Existing API clients expect every entry to be on a specific day.
product/cooking/meal-plan/entries-and-copies.md-29-
--
product/cooking/meal-plan/entries-and-copies.md-50-PUT /api/households/mealplans/{id} changes an entry.
product/cooking/meal-plan/entries-and-copies.md:51:If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry.
product/cooking/meal-plan/entries-and-copies.md-52-Otherwise it keeps its position, also when its meal type changes.
product/cooking/meal-plan/entries-and-copies.md-53-A recipe of another group answers 404.
product/cooking/meal-plan/entries-and-copies.md-54-Subscribers to changed entries are notified.
--
product/cooking/meal-plan/entries-and-copies.md-63-GET /api/households/mealplans pages through the household's entries, by date and position ascending unless another order is asked for. start_date and end_date limit the dates, both included.
product/cooking/meal-plan/entries-and-copies.md:64:With include_week_entries, a week entry that started before start_date but ends on or after it is included.
product/cooking/meal-plan/entries-and-copies.md-65-
product/cooking/meal-plan/entries-and-copies.md-66-#### Today's meals
product/cooking/meal-plan/entries-and-copies.md-67-
--
product/cooking/meal-plan/entries-and-copies.md-84-A copy has the meal type, recipe or title and text, and recipe scale of its source, and belongs to the requester.
product/cooking/meal-plan/entries-and-copies.md:85:A week entry is copied when its week starts in the stretch and stays a week entry.
product/cooking/meal-plan/entries-and-copies.md-86-The order within a day or week is that of the source.
product/cooking/meal-plan/entries-and-copies.md-87-
product/cooking/meal-plan/entries-and-copies.md-88-#### A copy covers at most 31 days
--
product/cooking/meal-plan/entries-and-copies.md-97-
product/cooking/meal-plan/entries-and-copies.md:98:With mode replace, the household's entries dated on the target days
... [5059 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie && grep -rniE "DEFAULT_LOCALE|DEFAULT_GROUP_LOCALE|preferred_locale|user\.locale" mealie --include=*.py | head; grep -n -iE 'locale|TZ\b|SMTP_' mealie/core/settings/settings.py | head -20
````
<details><summary>result, 824 chars</summary>

````
10:from dateutil.tz import tzlocal
277:        local_tz = tzlocal()
278:        now = datetime.now(local_tz)
337:    SMTP_HOST: str | None = None
338:    SMTP_PORT: str | None = "587"
339:    SMTP_FROM_NAME: str | None = "Mealie"
340:    SMTP_FROM_EMAIL: str | None = None
341:    SMTP_USER: MaskedNoneString = None
342:    SMTP_PASSWORD: MaskedNoneString = None
343:    SMTP_AUTH_STRATEGY: str | None = "TLS"  # Options: 'TLS', 'SSL', 'NONE'
346:    def SMTP_ENABLE(self) -> bool:
347:        return self.SMTP_FEATURE.enabled
350:    def SMTP_FEATURE(self) -> FeatureDetails:
352:            self.SMTP_HOST,
353:            self.SMTP_PORT,
354:            self.SMTP_FROM_NAME,
355:            self.SMTP_FROM_EMAIL,
356:            self.SMTP_AUTH_STRATEGY,
357:            self.SMTP_USER,
358:            self.SMTP_PASSWORD,
````
</details>

**15. Bash** 
````
cat > docs/spec/product/cooking/meal-plan/weekly-email.md <<'EOF'
# Weekly plan email

## Rules

### Everybody in the household gets the coming week's plan on Sunday evening

Every Sunday at 18:00, in the server's time zone, each member of a household gets an email with the meal plan of their own household.
Neither a member nor a household can switch it off.
Without e-mail set up on the server, nothing is sent.

### The coming week is the household's own week

The email covers seven days, from the household's [first day of the week](../general.md#weeks-start-on-the-households-first-day) that comes first on or after that Sunday.
With Monday these are Monday to Sunday, with Sunday, which is the default, the Sunday of sending to Saturday.

### The email names every planned meal

It lists the meals day by day, each with its meal type and the name of its recipe or its title and text, in the household's order.
A recipe's name links to the recipe.
Week entries that start on one of the seven days [come once, before the days](general.md#a-week-entry-is-shown-once).

### A week without meals sends no email

A household with no day or week entry to list gets no email that Sunday.

### The email is in US English

No language is stored for a member, so the email is written in US English for everybody.

### One email each Sunday

A member gets the email at most once for each Sunday, also after a restart.
It shows the plan as it is when it is sent, and later changes send no new one.
[An email that is over an hour late is dropped](../../general.md#scheduled-messages-are-not-sent-late-in-a-heap).
An email that fails for one member does not stop those to the others.
EOF
python3 - <<'EOF'
p='docs/spec/stories/cooking/meal-plan.md'
s=open(p).read()
s=s.replace("### Planner pages\n","### Weekly plan email\n\nAs a household we want everybody to be sent the coming week's meals on Sunday evening, so that all know what is coming without having to look it up.\n\n### Planner pages\n")
open(p,'w').write(s)
EOF
grep -n '^#' docs/spec/product/general.md | grep -iE 'late|heap'; git add -A docs/spec && git commit -q -F - <<'EOF'
docs: add the weekly meal plan email to the spec

The owner wants each household member to get the plan of the coming week by email on Sunday evening.
The code follows after the owner reads the spec.

Code: none (follows)
EOF
git status --short; git show --stat HEAD | tail -4; wc -c docs/spec/product/cooking/meal-plan/weekly-email.md
````
<details><summary>result, 331 chars</summary>

````
7:#### Groups and households are isolated
285:#### Scheduled messages are not sent late in a heap

 .../spec/product/cooking/meal-plan/weekly-email.md | 35 ++++++++++++++++++++++
 docs/spec/stories/cooking/meal-plan.md             |  4 +++
 2 files changed, 39 insertions(+)
1611 docs/spec/product/cooking/meal-plan/weekly-email.md
````
</details>

I added the weekly email to the spec and committed it on this branch with `Code: none (follows)`. The rules are in `docs/spec/product/cooking/meal-plan/weekly-email.md`, and there is a matching goal in `docs/spec/stories/cooking/meal-plan.md`.

**Check this first:** "everybody gets it" goes against an existing goal under *Planner pages*: somebody recovering from an eating disorder wants to come across meals only when they look for them. I wrote it as you asked, with no off switch. If you want one, note that the current rule on updates would make a new setting start as "off" for existing users, unless you make an exception.

What the spec now says that you didn't ask for:
1. *Everybody in the household…*: nobody can switch it off; nothing is sent if the server has no email set up.
2. *The coming week…*: it follows the household's first day of the week. With the default, Sunday, it covers that same Sunday to Saturday; with Saturday, it starts six days later.
3. *A week without meals…*: no email is sent, so not literally every Sunday.
4. *The email is in US English*: no language is stored for members.
5. *Everybody…*: "Sunday evening" means 18:00 in the server's time zone.
6. *One email each Sunday*: no repeat after changes or restarts; over an hour late, it is dropped; one failure doesn't stop the others.
7. *The email names every planned meal*: day by day, with meal type, recipe link or title and text; week entries come first.

No technical decisions changed.
