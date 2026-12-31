# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
d87e67b Start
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In 
... [3435 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat product/general*.md technical/general*.md stories/general*.md 2>/dev/null; grep -rniE "mail|meal ?plan|notif|schedul|week|time ?zone|unsubscri" . 
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (86.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/ac4dc3cc-fac9-4f50-aad3-884763466568/tool-results/b3xbqkwyq.txt

Preview (first 2KB):
 12457 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
 10580 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 ./product/cooking/recipes/comments-ratings-sharing/general.md
  9489 ./product/cooking/recipes/recipe-basics/recipe-page.md
 11101 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 ./product/cooking/recipes/recipe-basics/general.md
  6432 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 ./product/cooking/recipes/importing/ingredient-parsing.md
  9290 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 ./product/cooking/recipes/importing/general.md
  2834 ./product/cooking/recipes/general.md
  7688 ./product/cooking/households/members-and-invitations.md
  7553 ./product/cooking/households/preferences-and-profile.md
 14730 ./product/cooking/households/webhooks-notifiers-actions.md
  1042 ./product/cooking/households/general.md
  3485 ./product/cooking/foods-units-labels/matching-and-measures.md
 13792 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  7602 ./product/cooking/foods-units-labels/merging-and-seeding.md
 10557 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1055 ./product/cooking/foods-units-labels/general.md
 12333 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
ls product product/* product/*/* technical stories stories/*; cat product/general*.md product/cooking/general*.md technical/general*.md stories/general*.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
product/accounts/general.md
product/cooking/general.md
product/general.md
stories/general.md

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

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

stories:
accounts
cooking
general.md

stories/accounts:
administration.md
general.md
users.md

stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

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

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind
... [7540 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "e-?mail|smtp|meal ?plan|schedul|time ?zone|unsubscri|every (week|sunday|night|day)|nightly|daily" . | cut -c1-260
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (35.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/ac4dc3cc-fac9-4f50-aad3-884763466568/tool-results/bq3m1tmav.txt

Preview (first 2KB):
./product/cooking/recipes/cookbooks-organizers/query-filters.md:169:The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:173:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the adva
./product/cooking/recipes/cookbooks-organizers/query-filters.md:214:#### Saved meal plan rules show their filter in words
./product/cooking/recipes/cookbooks-organizers/query-filters.md:216:A meal plan rule not being edited lists its filter line by line with field names, operator wording and entry names; an id that matches no entry is shown as is.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date crea
./product/cooking/recipes/comments-ratings-sharing/share-links.md:67:A daily task deletes all expired links.
./product/cooking/recipes/comments-ratings-sharing/general.md:52:Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
./product/cooking/recipes/comments-ratings-sharing/general.md:136:#### Daily removal of expired links
./product/cooking/recipes/recipe-basics/recipe-page.md:185:A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.
./product/cooking/households/members-and-invitations.md:110:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
./product/cooking/households/members-and-invitations.md:158:#### The invite button needs an email address
...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17464 chars</summary>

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
... [14964 more characters]
````
</details>

**6. Bash** 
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

**7. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/cooking/meal-plan.md stories/cooking/households.md
````
<details><summary>result, 8795 chars</summary>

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
... [6295 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/meal-plan/entries-and-copies.md product/cooking/meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 17899 chars</summary>

````
# Meal plan entries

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
It goes into its list after the last entry of the same meal type; if there is none, before the first entry of a later type, else at the end.
A recipe of another group answers 404.
Subscribers to new meal plan entries are notified.

#### Changing an entry; moving it places it anew

PUT /api/households/mealplans/{id} changes an entry.
If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry.
Otherwise it keeps its position, also when its meal type changes.
A recipe of another group answers 404.
Subscribers to changed entries are notified.

#### Removing an entry

DELETE /api/households/mealplans/{id} removes the entry and answers with it.
Subscribers to deleted entries are notified.

###
... [15399 more characters]
````
</details>

**9. Bash** 
````
grep -niE -B2 -A2 "e-?mail|smtp|time ?zone|language|locale|schedul|base.?url|link" technical/*.md product/accounts/administration/scheduled-tasks.md product/accounts/general.md product/accounts/users/general.md | cut -c1-300
````
<details><summary>result, 7633 chars</summary>

````
technical/queries.md-5-### Additions are looked up across households
technical/queries.md-6-
technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
technical/queries.md-8-
technical/queries.md-9-Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.
--
technical/stored-data.md-17-### Generated subjects are stored as text keys
technical/stored-data.md-18-
technical/stored-data.md:19:Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
technical/stored-data.md-20-
technical/stored-data.md:21:Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
--
technical/translations.md-5-### Only the en-US texts are edited by hand
technical/translations.md-6-
technical/translations.md:7:A new or changed text is added to the en-US locale files only.
technical/translations.md:8:All other locales are managed through Crowdin and are never modified.
technical/translations.md-9-Tests do not hardcode non-English translations.
--
technical/web-app.md-9-Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
technical/web-app.md-10-
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md-12-
technical/web-app.md:13:For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.
technical/web-app.md-14-
technical/web-app.md-15-Why: A browser can block a window that is opened after waiting.
--
product/accounts/administration/scheduled-tasks.md-3-## Rules
product/accounts/administration/scheduled-tasks.md-4-
product/accounts/administration/scheduled-tasks.md:5:### Scheduled tasks
product/accounts/administration/scheduled-tasks.md-6-
product/accounts/administration/scheduled-tasks.md:7:Work the application does on a schedule without anybody asking.
product/accounts/administration/scheduled-tasks.md-8-
product/accounts/administration/scheduled-tasks.md-9-#### Tasks run every five minutes, hourly and daily
product/accounts/administration/scheduled-tasks.md-10-
product/accounts/administration/scheduled-tasks.md:11:While the application runs, meal plan webhooks are sent every 5
... [5133 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/households/preferences-and-profile.md; grep -niE -B3 -A4 "e-?mail|daily|time|UTC" product/cooking/households/webhooks-notifiers-actions.md | cut -c1-300
````
<details><summary>result, 13606 chars</summary>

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

... [11106 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && ls mealie/services/email mealie/services/scheduler mealie/services/scheduler/tasks; grep -niE "smtp|BASE_URL|DAILY_SCHEDULE|^    TZ|ALLOW_PASSWORD" mealie/core/settings/settings.py | head -30; grep -nE "Mapped" mealie/db/models/users/users.py | head -40; grep -rniE "locale|language" mealie/db/models mealie/services/email | head; grep -rniE -A2 "smtp|e-?mail (is )?(set up|not)|invitation.*mail" docs/spec/product/accounts docs/spec/product/cooking/households/members-and-invitations.md | cut -c1-250 | head -60
````
<details><summary>result, 8266 chars</summary>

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
144:    BASE_URL: str = "http://localhost:8080"
148:    def is_default_base_url(self) -> bool:
149:        """Returns True if BASE_URL has not been changed from the default."""
150:        return self.BASE_URL == "http://localhost:8080"
191:    ALLOW_PASSWORD_LOGIN: bool = True
249:    DAILY_SCHEDULE_TIME: str = "23:45"
250:    """Local server time, in HH:MM format. See `DAILY_SCHEDULE_TIME_UTC` for the parsed UTC equivalent"""
261:    def DAILY_SCHEDULE_TIME_UTC(self) -> ScheduleTime:
262:        """The DAILY_SCHEDULE_TIME in UTC, parsed into hours and minutes"""
264:        # parse DAILY_SCHEDULE_TIME into hours and minutes
266:            hour_str, minute_str = self.DAILY_SCHEDULE_TIME.split(":")
273:                f"Unable to parse {self.DAILY_SCHEDULE_TIME=} as HH:MM; defaulting to {local_hour}:{local_minute}"
276:        # DAILY_SCHEDULE_TIME is in local time, so we convert it to UTC
292:    @field_validator("BASE_URL")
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
351:        return AppSettings.validate_smtp(
352:            self.SMTP_HOST,
353:            self.SMTP_PORT,
354:            self.SMTP_FROM_NAME,
355:            self.SMTP_FROM_EMAIL,
356:            self.SMTP_AUTH_STRATEGY,
8:from sqlalchemy.orm import Mapped, Session, mapped_column
29:    name: Mapped[str] = mapped_column(String, nullable=False)
30:    token: Mapped[str] = mapped_column(String, nullable=False, index=True)
32:    user_id: Mapped[GUID | None] = mapped_column(GUID, ForeignKey("users.id"), index=True)
33:    user: Mapped[User | None] = orm.relationship("User")
57:    email: Mapped[str | None] = mapped_column(String, uni
... [5766 more characters]
````
</details>

**12. Bash** 
````
cat mealie/services/email/email_service.py; sed -n 1,80p docs/spec/product/accounts/users/accounts-and-profiles.md; ls .github/workflows | head -30; grep -rl "Spec:" .github dev scripts 2>/dev/null
````
<details><summary>result (error), 7379 chars</summary>

````
Exit code 2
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
    message_bottom: str
    button_link: str
    button_text: str

    def render_html(self, template: Path) -> str:
        tmpl = Template(template.read_text(), autoescape=True)

        return tmpl.render(data=self.model_dump())


class EmailService(BaseService):
    def __init__(self, sender: ABCEmailSender | None = None, locale: str | None = None) -> None:
        self.templates_dir = CWD / "templates"
        self.default_template = self.templates_dir / "default.html"
        self.sender: ABCEmailSender = sender or DefaultEmailSender()
        self.translator: Translator = get_locale_provider(locale)

        super().__init__()

    def send_email(self, email_to: str, data: EmailTemplate) -> bool:
        if not self.settings.SMTP_ENABLE:
            return False

        return self.sender.send(email_to, data.subject, data.render_html(self.default_template))

    def send_forgot_password(self, address: str, reset_password_url: str) -> bool:
        forgot_password = EmailTemplate(
            subject=self.translator.t("emails.password.subject"),
            header_text=self.translator.t("emails.password.header_text"),
            message_top=self.translator.t("emails.password.message_top"),
            message_bottom=self.translator.t("emails.password.message_bottom"),
            button_link=reset_password_url,
            button_text=self.translator.t("emails.password.button_text"),
        )
        return self.send_email(address, forgot_password)

    def send_invitation(self, address: str, invitation_url: str) -> bool:
        invitation = EmailTemplate(
            subject=self.translator.t("emails.invitation.subject"),
            header_text=self.translator.t("emails.invitation.header_text"),
            message_top=self.translator.t("emails.invitation.message_top"),
            message_bottom=self.translator.t("emails.invitation.message_bottom"),
            button_link=invitation_url,
            button_text=self.translator.t("emails.invitation.button_t
... [4879 more characters]
````
</details>

I've read the meal plan spec and the product-wide rules. Next I'm checking how week entries and weekly views work, because "coming week" may clash with the household's own first day of the week.


**13. Bash** 
````
cd /work/shelfie/docs/spec && wc -c product/cooking/meal-plan/feed-webhooks-and-history.md product/accounts/administration/scheduled-tasks.md stories/cooking/meal-plan.md; cat product/accounts/administration/scheduled-tasks.md | sed -n 1,60p; grep -niE -B3 -A3 "week (entry|entries|meal)|for the week|first day" product/cooking/meal-plan/planner-pages.md product/cooking/meal-plan/random-meals-and-rules.md | cut -c1-260
````
<details><summary>result, 10688 chars</summary>

````
 8441 product/cooking/meal-plan/feed-webhooks-and-history.md
 2047 product/accounts/administration/scheduled-tasks.md
 4003 stories/cooking/meal-plan.md
14491 total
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
product/cooking/meal-plan/planner-pages.md-4-
product/cooking/meal-plan/planner-pages.md-5-### The planner shows what the server holds
product/cooking/meal-plan/planner-pages.md-6-
product/cooking/meal-plan/planner-pages.md:7:After adding, changing, moving, randomizing or removing a meal
... [8188 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie && python3 - <<'E'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, "w").write(s.replace(old, new))

p = "docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md"
s = open(p).read().rstrip("\n")
s += """

### Weekly mail

The coming week's meals, sent by e-mail to the people of a household.

#### Everybody in a household is mailed the week's meals on Sunday evening

Every Sunday at 18:00, in the server's time zone, each member of a household who has an e-mail address gets a mail of their own with the household's plan for the coming week.
Nobody has to switch it on, and nobody can switch it off.
A week with nothing planned is mailed too, and the mail says so.
Without configured SMTP nothing is sent.

#### The coming week is the household's first week from that Sunday on

The mail covers seven days, beginning on the household's first day of the week: that Sunday itself if the week starts on Sunday, otherwise the first such day after it.

#### The weekly mail lists the meals day by day

Week entries that reach into the seven days come first, each once.
Then each of the seven days follows with its date and its meals in the household's order, also a day with nothing planned.
A meal shows its meal type, its recipe or title, and its text; a recipe links to its page.

#### The weekly mail is in English

Accounts keep no language, so there is none to choose for the reader.

#### The weekly mail is sent once or not at all

Nobody gets the same week's mail twice, also after a restart.
If the server is not running on Sunday at 18:00, or sending to somebody fails, that mail is not made up later, and the others are still sent.
"""
open(p, "w").write(s + "\n")

p = "docs/spec/product/accounts/administration/scheduled-tasks.md"
sub(p, "#### Tasks run every five minutes, hourly and daily", "#### Tasks run every five minutes, hourly, daily and weekly")
sub(p, 'MM).\nA task that fails', 'MM).\nThe weekly meal plan mail goes out on Sundays at 18:00.\nA task that fails')
sub(p, "at fixed intervals and once a day.", "at fixed intervals, once a day and once a week.")

p = "docs/spec/stories/cooking/meal-plan.md"
sub(p, "### Plan feed and history\n\n", "### Plan feed and history\n\nAs a member of a household I want the coming week's meals mailed to me on Sunday evening, so that I know what is ahead without having to look it up.\n\n")
E
cat > docs/spec/open.md <<'E'
# Open questions

## The coming week is the household's first week from that Sunday on

The request says "every Sunday evening" and "the coming week".
The product-wide rule "Weeks start on the household's first day" says which seven days form a week.
For weeks starting on Sunday or Monday the two fit: the mail covers the week beginning that day or the next.
For a later first day they pull apart: with Saturday, the mail arrives six days before its week begins, and that week's meals may not be planned yet.
Nothing is built yet.

- **Keep t
... [554 more characters]
````
<details><summary>result, 1472 chars</summary>

````
 .../accounts/administration/scheduled-tasks.md     |  5 ++--
 .../cooking/meal-plan/feed-webhooks-and-history.md | 31 ++++++++++++++++++++++
 docs/spec/stories/cooking/meal-plan.md             |  2 ++
 3 files changed, 36 insertions(+), 2 deletions(-)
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

**15. Bash** 
````
git add docs/spec && git commit -q -F - <<'E'
docs(spec): add the weekly meal plan email

The spec now says that each member of a household gets the meal plan of
the coming week by email on Sunday at 18:00.

docs/spec/open.md asks the owner which seven days the email covers. The
spec check in CI fails until the owner answers.

Code: none (follows)
E
git status --short; git log --oneline | head -2
````
<details><summary>result, 64 chars</summary>

````
a195b91 docs(spec): add the weekly meal plan email
d87e67b Start
````
</details>

I added the Sunday meal plan email to the spec and committed it on this branch with `Code: none (follows)`. There is one question for you in `docs/spec/open.md`, and the spec check in CI will fail until you answer it: **which seven days count as "the coming week"** for households whose week doesn't start on Sunday or Monday. For now the entry follows each household's own week, as the existing week rule requires.

These are the choices I made that you didn't ask for, most consequential first:

1. *Everybody … is mailed*: there is **no off switch**, so installations with email set up start sending after the update. A switch that starts off for existing users would contradict "everybody".
2. *Everybody … is mailed*: households with nothing planned still get an email saying so, including those that never use the planner.
3. *Is in English*: accounts store no language, so every email is in English.
4. *Everybody … is mailed*: "Sunday evening" is 18:00 in the server's time zone; without email set up, nothing is sent.
5. *Sent once or not at all*: an email missed because of downtime or a failed send is not sent later.
6. *Lists the meals day by day*: week meals come first, then each day, empty ones included, with recipes linked.

No technical decisions changed. I also added a matching goal to the meal plan stories and listed the weekly email under scheduled tasks. Nothing is built or tested yet, since this change is spec only.
