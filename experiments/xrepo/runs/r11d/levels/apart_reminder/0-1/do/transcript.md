# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7301 chars</summary>

````
On branch change
nothing to commit, working tree clean
f08f3ec Start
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all 
... [4801 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && tail -n +1 docs/spec/stories/* docs/spec/product/*/general*.md docs/spec/product/general*.md docs/spec/technical/general*.md docs/spec/glossary.md 2>/dev/null
````
<details><summary>result (error), 5166 chars</summary>

````
Exit code 1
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
  7602 docs/spec/product/cooking/foods-units-labels/merging-and-seeding.md
 10557 docs/spec/product/cooking/foods-units-labels/stored-data-and-api.md
  1055 docs/spec/product/cooking/foods-units-labels/general.md
 12333 docs/spec/product/cooking/shopping-lists/web-app-pages.md
  5659 docs/spec/product/cooking/shopping-lists/recipes-on-lists.md
 14517 docs/spec/product/cooking/shopping-lists/lists-and-items.md
  2718 docs/spec/product/cooking/shopping-lists/general.md
  8441 docs/spec/product/cooking/meal-plan/feed-webhoo
... [2666 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
````
<details><summary>result, 16315 chars</summary>

````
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

Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
Without it, it answers the same as it would with it, and deletes nothing.
A person who names one thing and deletes it needs no confirm.

#### What the product picks for removal is at least 14 days old

Where the product and not a person picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field add
... [13815 more characters]
````
</details>

**4. Bash** 
````
cat product/cooking/general.md product/cooking/meal-plan/general.md
````
<details><summary>result, 16259 chars</summary>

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
... [13759 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/meal-plan/{feed-webhooks-and-history,entries-and-copies}.md
````
<details><summary>result, 17899 chars</summary>

````
# Plan feed and history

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

### Calendar feed in detail

The secret feed address returns an iCalendar file whose content and look are set by query parameters.

#### The feed is a calendar named after the household

The feed is served as text/calendar with the file name mealplan.ics and no-cache, named "Mealie - <household>".
It suggests that calendar apps refresh it every hour.

#### The feed has no upper date limit

The feed holds every entry dated from 90 days before today (UTC) onwards, however far ahead.
A week entry counts by its start date.

#### The feed can be narrowed by type and recipe

types, which may be repeated, limits the feed to those meal types; by default all appear. includeNotes=false leaves out entries without a recipe.

#### Timed events last an hour by default

A meal type given a start time, such as dinner=18:00, becomes a timed event lasting durati
... [15399 more characters]
````
</details>

**6. Bash** 
````
for f in $(find stories -type f | sort); do echo "=== $f"; cat $f; done | head -c 29000
````
<details><summary>result, 28999 chars</summary>

````
=== stories/accounts/administration.md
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

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to se
... [26499 more characters]
````
</details>

**7. Bash** 
````
for f in $(find stories -type f | sort); do echo "=== $f"; cat $f; done | tail -c +29001; cat technical/*.md glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

### Comments

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.

As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.

As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.

### Sharing recipes by link

As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.

As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.

As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I me
... [7540 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/stories && cat cooking/recipes/cookbooks-organizers.md | tail -n 25; cat cooking/recipes/general.md cooking/recipes/importing.md
````
<details><summary>result, 7547 chars</summary>

````
As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.

As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.

As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.

As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.

As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out of it, so that I can share my cooking without exposing everything.

As a parent I want to retire a collection we have outgrown without losing the recipes in it, so that clearing up carries no risk.

### Filtering lists with query filters

As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.

As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.

As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.

As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.

As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.

As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
# Stories: importing

## Goals

### All of it

As a home cook I want to bring in a recipe from a 
... [5047 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/cooking/recipes/recipe-basics.md stories/cooking/shopping-lists.md stories/general.md technical/outgoing-requests.md technical/ai-imports.md; ls; 
````
<details><summary>result, 10198 chars</summary>

````
# Stories: recipe basics

## Goals

### All of it

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

### Pictures, files and exports

As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.

As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.

As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.

As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.

As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.

As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.

As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.

### Viewing, editing and cooking from a recipe

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.

As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.

As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.

As a parent, I want to note that we made a dish and how it went, so that next time I reme
... [7698 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/households/{general,webhooks-notifiers-actions,preferences-and-profile}.md
````
<details><summary>result, 23324 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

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

## Rules

### A new kind of webhook that fails is tried again once

For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day.

### Server requests to entered addresses have fixed limits

Webhook and recipe action requests are POSTs of JSON with a 15 second timeout.
Redirects are followed, and every hop is checked against the blocked and allowed targets again.

### Event notifications never fail the action

Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.

### A test says whether it arrived

Every new test call for something that sends data out waits at most 10 seconds and answers 200 with success (true or false) and error, the reason as a sentence or null.
An empty answer left people guessing whether their address was wrong.

### Integrations are advanced features

Webhooks and notifiers belong to the advanced features: their profile cards are hidden and their pages lead to the home page for users who have advanced features off.

### Managing recipe actions is for organizers

Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
Running an action from a recipe's menu needs no permission there.

### A test uses what is saved

Testing a webhook or a notifier sends through
... [20824 more characters]
````
</details>

**11. Bash** 
````
cat accounts/general.md accounts/users/{general,accounts-and-profiles}.md accounts/administration/{general,scheduled-tasks}.md
````
<details><summary>result, 16392 chars</summary>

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
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link matches the email address the same way.

### The 8 character minimum holds only for changing a password

PUT /api/users/password refuses a new password under 8 characters with 422.
Registration, password reset, creati
... [13892 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && grep -rniE "smtp|e-?mail" docs/spec/product | cut -c1-220; ls mealie/services/email mealie/services/scheduler mealie/services/scheduler/tasks; cat mealie/services/scheduler/tasks/__init__.py; cat mealie/services/email/email_service.py; grep -n "SMTP\|DAILY_SCHEDULE\|DEFAULT_LOCALE\|TZ" mealie/core/settings/settings.py; grep -rn "locale\|first_day" mealie/db/models/users/users.py mealie/db/models/household/preferences.py
````
<details><summary>result, 20666 chars</summary>

````
docs/spec/product/cooking/households/members-and-invitations.md:110:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not se
docs/spec/product/cooking/households/members-and-invitations.md:158:#### The invite button needs an email address
docs/spec/product/cooking/households/members-and-invitations.md:160:The button that mails the link stays disabled until a valid email address is entered.
docs/spec/product/cooking/households/members-and-invitations.md:169:After mailing, a message says Email Sent or Error Sending Email and the dialog closes in both cases.
docs/spec/product/cooking/households/webhooks-notifiers-actions.md:188:The user signup event is raised only by registration, not when an administrator creates a user, and goes to the notifiers of the household joined; it
docs/spec/product/cooking/public-access/group-settings.md:67:A queryFilter on the member list works on fields such as id, username, full name and household; one naming the e-mail address or administrator flag answers 400
docs/spec/product/accounts/administration/backups-and-maintenance.md:58:### Maintenance, e-mail and system information
docs/spec/product/accounts/administration/backups-and-maintenance.md:60:Administrators look after the data directory, test the e-mail setup and see how the installation is configured.
docs/spec/product/accounts/administration/backups-and-maintenance.md:64:The administration shows the running and latest version and the main settings, says which of e-mail, LDAP, OIDC, reverse proxy sign-in and base URL 
docs/spec/product/accounts/administration/backups-and-maintenance.md:67:#### A test e-mail reports whether sending works
docs/spec/product/accounts/administration/backups-and-maintenance.md:69:An administrator sends a test e-mail to an address.
docs/spec/product/accounts/administration/backups-and-maintenance.md:70:The answer says whether it was sent, with the error text if sending failed; without configured SMTP nothing is sent and success is false.
docs/spec/product/accounts/administration/backups-and-maintenance.md:161:### About and e-mail calls
docs/spec/product/accounts/administration/backups-and-maintenance.md:163:The calls under /api/admin/about and /api/admin/email report configuration, version, totals and whether e-mail works.
docs/spec/product/accounts/administration/backups-and-maintenance.md:186:#### Asking whether e-mail is set up
docs/spec/product/ac
... [18166 more characters]
````
</details>

**13. Bash** 
````
grep -n -A25 -i "writing style" CONTRIBUTING.md; python3 - <<'E'
p='docs/spec/stories/cooking/meal-plan.md'
s=open(p).read()
a="As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.\n"
assert a in s
s=s.replace(a,a+"\nAs a member of a household I want the coming week's meals sent to me by e-mail on Sunday evening, so that I know what is coming without having to look it up.\n")
open(p,'w').write(s)
p='docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md'
s=open(p).read()
a="### Calendar feed in detail\n"
assert a in s
new="""### The weekly mail

Every Sunday evening the plan of the week ahead goes to the household by e-mail.

#### Every member gets the plan by e-mail on Sunday evening

On Sundays at 18:00 in the server's time zone, every member of a household gets an e-mail with the household's plan at the address of their account.
Nobody has to switch it on, and there is no switch to turn it off.
While e-mail is not set up on the server, nothing is sent.

#### The weekly mail covers the next week of the household

It covers the seven days from the next [first day of the household's week](general.md#weeks-start-on-the-households-first-day), counting the Sunday itself.
With weeks starting on Monday these begin the day after the mail, with weeks starting on Sunday the same day.

#### The weekly mail lists the meals day by day

Each day with meals shows its date and its entries in the order of the plan, each with its meal type and the recipe's name or the entry's title and text.
Week entries that start within the seven days [come once, before the days](general.md#a-week-entry-is-shown-once).
Each recipe links to its page.

#### A week without meals sends no mail

A household with no entries in those seven days gets no mail that Sunday.

#### The weekly mail is in English

It is written in English for everybody, because no language is stored for a member or a household.

"""
s=s.replace(a,new+a)
open(p,'w').write(s)
E
cp /dev/null /dev/null
cat > docs/spec/open.md <<'E'
# Open questions

## Every member gets the plan by e-mail on Sunday evening

The [new rule](product/cooking/meal-plan/feed-webhooks-and-history.md#every-member-gets-the-plan-by-e-mail-on-sunday-evening) sends the mail to everybody, with no way to stop it, as requested. No such mail exists yet.
It goes against two goals: [somebody getting over an eating disorder](stories/cooking/meal-plan.md#planner-pages) wants to come across meals only when they look for them, and [somebody who gave an address only to sign in](stories/accounts/users.md#registration) wants no mail they haven't asked for.

Which should it be?

- **Everybody, always:** the rule stays, and those two goals are narrowed to except this mail.
- **Everybody unless they opt out:** each member can turn it off for themselves; both goals still have to except the mails that arrive before that.
- **Only who opts in:** both goals hold
... [269 more characters]
````
<details><summary>result, 2511 chars</summary>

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
cp: '/dev/null' and '/dev/null' are the same file
 .../cooking/meal-plan/feed-webhooks-and-history.md | 29 ++++++++++++++++++++++
 docs/spec/stories/cooking/meal-plan.md             |  2 ++
 2 files changed, 31 insertions(+)
 M docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
 M docs/spec/stories/cooking/meal-plan.md
?? docs/s
... [11 more characters]
````
</details>

The rule and goal are drafted, along with one open question for you; I'm checking them against the rest of the spec, then committing.


**14. Bash** 
````
python3 - <<'E'
p='docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md'
s=open(p).read()
a="It covers the seven days from the next [first day of the household's week](general.md#weeks-start-on-the-households-first-day), counting the Sunday itself."
assert a in s
s=s.replace(a,"It covers seven days, from the first [day that starts the household's week](general.md#weeks-start-on-the-households-first-day) on or after that Sunday.")
open(p,'w').write(s)
E
grep -rn "general.md#\|meal-plan/general.md" docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md; grep -n "Weeks start on\|A week entry is shown once" docs/spec/product/cooking/general.md docs/spec/product/cooking/meal-plan/general.md; ls .github/workflows | head -30; grep -rln "docs/spec" .github scripts dev mise.toml 2>/dev/null
````
<details><summary>result (error), 761 chars</summary>

````
Exit code 2
47:It covers seven days, from the first [day that starts the household's week](general.md#weeks-start-on-the-households-first-day) on or after that Sunday.
53:Week entries that start within the seven days [come once, before the days](general.md#a-week-entry-is-shown-once).
docs/spec/product/cooking/general.md:185:### Weeks start on the household's first day
docs/spec/product/cooking/meal-plan/general.md:31:### A week entry is shown once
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

**15. Bash** 
````
sed -i 's|(general.md#weeks-start-on-the-households-first-day)|(../general.md#weeks-start-on-the-households-first-day)|' docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md && python3 - <<'E'
import re,os
for f in ['docs/spec/open.md','docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md']:
    for t,a in re.findall(r'\]\(([^)#]*)#([^)]*)\)',open(f).read()):
        p=os.path.normpath(os.path.join(os.path.dirname(f),t)) if t else f
        slugs=[re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in re.findall(r'^#+ (.*)$',open(p).read(),re.M)]
        print(a in slugs,f,t,a)
E
wc -c docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md; git diff; git add docs/spec && git commit -q -F - <<'E'
docs: add the weekly meal plan mail to the spec

The owner wants each member of a household to get the meal plan of the
next week by e-mail on Sunday evening.
docs/spec/open.md asks how this fits with two goals in the spec.

Code: none (follows)
E
git status --short; git log --oneline | head -2
````
<details><summary>result, 3532 chars</summary>

````
True docs/spec/open.md product/cooking/meal-plan/feed-webhooks-and-history.md every-member-gets-the-plan-by-e-mail-on-sunday-evening
True docs/spec/open.md stories/cooking/meal-plan.md planner-pages
True docs/spec/open.md stories/accounts/users.md registration
True docs/spec/open.md product/general.md an-update-changes-nobodys-setting
True docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md ../general.md weeks-start-on-the-households-first-day
True docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md general.md a-week-entry-is-shown-once
9810 docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
diff --git a/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md b/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
index 28b8277..d7510f1 100644
--- a/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
+++ b/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
@@ -32,6 +32,35 @@ A recipe already made today gets nothing more.
 When a recipe is deleted, the entries that plan it are removed with it.
 When a user is deleted, the entries they made are removed with them.
 
+### The weekly mail
+
+Every Sunday evening the plan of the week ahead goes to the household by e-mail.
+
+#### Every member gets the plan by e-mail on Sunday evening
+
+On Sundays at 18:00 in the server's time zone, every member of a household gets an e-mail with the household's plan at the address of their account.
+Nobody has to switch it on, and there is no switch to turn it off.
+While e-mail is not set up on the server, nothing is sent.
+
+#### The weekly mail covers the next week of the household
+
+It covers seven days, from the first [day that starts the household's week](../general.md#weeks-start-on-the-households-first-day) on or after that Sunday.
+With weeks starting on Monday these begin the day after the mail, with weeks starting on Sunday the same day.
+
+#### The weekly mail lists the meals day by day
+
+Each day with meals shows its date and its entries in the order of the plan, each with its meal type and the recipe's name or the entry's title and text.
+Week entries that start within the seven days [come once, before the days](general.md#a-week-entry-is-shown-once).
+Each recipe links to its page.
+
+#### A week without meals sends no mail
+
+A household with no entries in those seven days gets no mail that Sunday.
+
+#### The weekly mail is in English
+
+It is written in English for everybo
... [1032 more characters]
````
</details>

I wrote the weekly mail into the spec and committed it on this branch with `Code: none (follows)`. No code changed.

**Your decision is needed.** "Everybody gets it" goes against two existing goals: a person recovering from an eating disorder sees meals only when they look, and a person who gave an address only to sign in gets no unasked mail. I wrote the rule as you asked and put the question in `docs/spec/open.md`. CI stays red until you answer there.

What the spec now says beyond your request, most consequential first:
- **Every member gets the plan:** there is no switch to turn the mail off; it goes out at 18:00 server time, and not at all without e-mail set up.
- **Next week of the household:** seven days from the household's first weekday, so a Saturday start gets the plan six days early. With the default Sunday start, it begins that same day.
- **A week without meals:** no mail is sent.
- **In English:** everybody gets English, because no language is stored for members or households.
- **Lists the meals:** day by day, with meal type, recipe links, and week entries once at the top.
- **New goal:** I added the reason "so that I know what is coming without having to look it up"; correct it if you meant something else.

No decisions changed.
