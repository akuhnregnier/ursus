# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls docs/spec docs/spec/* && git status && git log --oneline | head -15
````
<details><summary>result, 5945 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [3445 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; cat product/general*.md product/cooking/general*.md product/accounts/general*.md technical/general*.md 2>/dev/null; ls product/*
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (33.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/2e3f20aa-bd56-4ce7-ba6d-db3d328476a1/tool-results/b5hpn5ut5.txt

Preview (first 2KB):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
 10303 ./product/cooking/recipes/recipe-basics/recipe-page.md
 12273 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 ./product/cooking/recipes/recipe-basics/general.md
  7303 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 ./product/cooking/recipes/importing/ingredient-parsing.md
 10362 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 ./product/cooking/recipes/importing/general.md
  3466 ./product/cooking/recipes/general.md
  8746 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
  1559 ./product/cooking/households/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1510 ./product/cooking/foods-units-labels/general.md
 13190 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/general*.md; cat product/cooking/general*.md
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
find product -type f | sort | grep -vE 'recipes/|foods-|shopping'; cat product/cooking/households/general.md; ls technical; cat technical/general*.md; grep -rniE 'e-?mail|sunday|weekly|time ?zone|schedul|meal ?plan' --include=*.md . | cut -c1-220
````
<details><summary>result, 2202 chars</summary>

````
<persisted-output>
Output too large (33.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/2e3f20aa-bd56-4ce7-ba6d-db3d328476a1/tool-results/bt6l5qkw2.txt

Preview (first 2KB):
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
product/general.md
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

## Rules

...
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/general.md"
}
````
<details><summary>result, 5375 chars</summary>

````
1	# Rules for the whole meal plan
2	
3	A household plans what it eats on a day or in a week, and the rest of the product acts on that plan.
4	
5	## Goals
6	
7	As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.
8	
9	As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.
10	
11	As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.
12	
13	## Rules
14	
15	### Another household's plan items do not exist
16	
17	Reading, replacing or deleting an entry or plan rule by an id that is unknown or belongs to another household answers 404.
18	
19	### Changes replace the whole item
20	
21	Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value.
22	An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date becomes a day entry.
23	
24	### Malformed plan data is refused before anything changes
25	
26	A request with an unknown meal type, an end date that is not 6 days after the date, or a date that cannot be read answers 422 and stores nothing.
27	This holds for adding and changing entries, random picks and reordering.
28	
29	### Plan dates are calendar days without a time zone
30	
31	An entry stores only a date.
32	Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
33	
34	### Only a person's request puts meals on the plan
35	
36	No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose.
37	Meals that nobody had chosen were shopped for and cooked by mistake.
38	
39	### A week entry is shown once
40	
41	Any new view or export of the plan that is laid out by days shows a week entry once, before the first day of its week, and never once on each of its seven days.
42	Seven copies looked like seven meals to cook.
43	
44	### An overview of the plan covers at most 92 days
45	
46	A new call that sums up or exports the plan between two dates covers at most 92 days, both included; a longer stretch is refused with 422.
47	Requests over year
... [2875 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md"
}
````
<details><summary>result, 9937 chars</summary>

````
1	# Plan feed and history
2	
3	## Goals
4	
5	As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.
6	
7	As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.
8	
9	As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.
10	
11	As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.
12	
13	As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.
14	
15	As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.
16	
17	## Rules
18	
19	### What acts on the plan
20	
21	#### The calendar feed shows the plan
22	
23	GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
24	Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
25	A day entry whose type has a start time is timed; every other entry is an all-day event.
26	
27	#### The feed is off until a household manager enables it
28	
29	The feed address holds a secret token of the household.
30	There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
31	Members can read the token.
32	The household preferences neither show it nor clear it.
33	
34	#### Webhooks send the planned meals
35	
36	An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
37	Without entries nothing is sent.
38	
39	#### Planned recipes enter the recipe history
40	
41	A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
42	A recipe already made today gets nothing more.
43	
44	#### Deleting a recipe or a user removes their entries
45	
46	When a recipe is deleted, the ent
... [7437 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/households/preferences-and-profile.md"
}
````
<details><summary>result, 9138 chars</summary>

````
1	# Household preferences
2	
3	## Goals
4	
5	As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.
6	
7	As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.
8	
9	As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.
10	
11	As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.
12	
13	As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest something we haven't had in a while.
14	
15	As a flatmate I want my profile to offer only the things I am allowed to do, so that I don't keep running into doors that are closed to me.
16	
17	As the flatmate who keeps our kitty I want to look up at the end of the month what was bought, so that I can settle up with the others.
18	
19	## Rules
20	
21	### A preference that is left out stays as it was
22	
23	Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
24	A household became private again because an app didn't send the field.
25	
26	### A new preference changes nothing for existing households
27	
28	A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
29	People disliked finding that an update had changed how their kitchen works.
30	
31	### Statistics say whose things they count
32	
33	A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
34	Families took the group's numbers for their own.
35	
36	### Household and preferences
37	
38	What a household is set to, and what its preferences change.
39	
40	#### A member reads their household
41	
42	Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.
43	
44	#### A household manager changes the preferences
45	
46	A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
47	
48	#### A new household starts from t
... [6638 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/accounts/administration/scheduled-tasks.md"
}
````
<details><summary>result, 3172 chars</summary>

````
1	# Recurring work
2	
3	## Goals
4	
5	As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.
6	
7	As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.
8	
9	As somebody who locked themselves out by mistyping I want to be let back in after a while without asking anybody, so that I can cook even when our administrator is away.
10	
11	As a cook I want what we planned to eat to reach the other services we rely on without anybody sending it, so that reminders at home happen on their own.
12	
13	As an administrator with little time I want routine tidying to happen at an hour that suits our home, so that it doesn't get in the way of cooking.
14	
15	As an administrator I want one chore going wrong not to stop the others, so that the installation keeps looking after itself until I get to it.
16	
17	## Rules
18	
19	### Scheduled tasks
20	
21	Work the application does on a schedule without anybody asking.
22	
23	#### Tasks run every five minutes, hourly and daily
24	
25	While the application runs, meal plan webhooks are sent every 5 minutes, lockouts are checked hourly, and clean-ups and the recipe history run daily at DAILY_SCHEDULE_TIME (server local time, 23:45 by default and when not written as "Households":MM).
26	A task that fails is logged and does not stop the others.
27	
28	#### A daily task deletes what has expired
29	
30	Daily, expired recipe share links, expired group data exports with their files, invitations older than 4 days and password reset tokens older than their lifetime are deleted.
31	
32	#### A daily task keeps at most 100 checked items per shopping list
33	
34	Daily, each shopping list with more than 100 checked items loses the checked items changed longest ago.
35	Unchecked items stay, and the removal is announced like any other.
36	
37	### Scheduler
38	
39	The running application starts recurring tasks itself, at fixed intervals and once a day.
40	
41	#### No task runs at the moment of startup
42	
43	The five-minute and hourly tasks first run one interval after the application starts, and daily tasks at the next scheduled time.
44	Runs missed while it was stopped are not made up.
45	
46	#### Tasks of one interval run one after another
47	
48	The tasks of an interval run in turn, and the wait for the next run begins when the last one ends, so
... [672 more characters]
````
</details>

**9. Bash** 
````
cat technical/general*.md; ls technical; cat technical/outgoing-requests.md; grep -rniE 'e-?mail|smtp|sunday|weekly|time ?zone|meal ?plan.*(send|mail)' --include=*.md . | grep -v 'product/general.md' | cut -c1-220
````
<details><summary>result, 16202 chars</summary>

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
./product/cooking/recipes/comments-ratings-sharing/general.md:66:Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
./product/cooking/recipes/comments-ratings-sharing/general.md:103:The calendars for a share link's expiry, the made-this date and the last-made date start the week on the household's first day of the week, Sunday if none
./product/cooking/households/members-and-invitations.md:124:The mail call answers 200 with success false when sending fails; error carries the failure text if sending raised one and is empty when e-mail is not set up.
./product/cooking/households/members-and-invitations.md:172:#### The invite button needs an email address
./product/cooking/households/members-and-invitations.md:174:The button that mails the link stays disabled until a valid email address is entered.
./product/cooking/households/members-and-invitations.md:183:After mailing, a message says Email Sent or Error Sending Email and the dialog closes in both cases.
./product/cooking/households/preferences-and-profile.md:151:The household chooses any weekday as first day of the week, Sunday if none is set.
./product/cooking/households/webhooks-notifiers-actions.md:70:A time given with a time zone is kept as the UTC time of day.
./product/cooking/households/webhooks-notifiers-actions.md:202:The user signup event is raised only by registration, not when an administrator creates a user, and goes to the notifiers of the household joined; its data h
./product/cooking/meal-plan/feed-webhooks-and-history.md:24:Query parame
... [13702 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && ls mealie/services/email mealie/services/scheduler mealie/services/scheduler/tasks; cat mealie/services/scheduler/scheduler_service.py; grep -rnE 'TZ\b|tzinfo|daily_schedule_time|SMTP_ENABLE|DAILY_SCHEDULE' mealie --include=*.py | head -50; cat mealie/services/email/email_service.py; grep -nE 'locale|language' mealie/db/models/users/users.py mealie/db/models/household/preferences.py
````
<details><summary>result, 10063 chars</summary>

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
import asyncio
from datetime import UTC, datetime, timedelta
from pathlib import Path

from mealie.core import root_logger
from mealie.core.config import get_app_settings
from mealie.services.scheduler.runner import repeat_every

from .scheduler_registry import SchedulerRegistry

logger = root_logger.get_logger()

CWD = Path(__file__).parent

MINUTES_DAY = 1440
MINUTES_5 = 5
MINUTES_HOUR = 60


class SchedulerService:
    @staticmethod
    async def start():
        await run_minutely()
        await run_hourly()

        # Wait to trigger our daily run until our given "daily time", so having asyncio handle it.
        asyncio.create_task(schedule_daily())


async def schedule_daily():
    now = datetime.now(UTC)
    daily_schedule_time = get_app_settings().DAILY_SCHEDULE_TIME_UTC
    logger.debug(f"Current time is {now} and DAILY_SCHEDULE_TIME (in UTC) is {daily_schedule_time}")

    next_schedule = now.replace(
        hour=daily_schedule_time.hour, minute=daily_schedule_time.minute, second=0, microsecond=0
    )
    delta = next_schedule - now
    if delta < timedelta(0):
        next_schedule = next_schedule + timedelta(days=1)
        delta = next_schedule - now

    hours_until, seconds_reminder = divmod(delta.total_seconds(), 3600)
    minutes_until, seconds_reminder = divmod(seconds_reminder, 60)
    seconds_until = round(seconds_reminder)
    logger.debug("Time left: %02d:%02d:%02d", hours_until, minutes_until, seconds_until)

    target_time = next_schedule.replace(microsecond=0, second=0)
    logger.info("Daily tasks scheduled for %s", str(target_time))

    wait_seconds = delta.total_seconds()
    await asyncio.sleep(wait_seconds)
    await run_daily()


def _scheduled_task_wrapper(callable):
    try:
        callable()
    except Exception as e:
        logger.error("Error in scheduled task func='%s': exception='%s'", callable.__name__, e)


@repeat_every(minutes=MINUTES_DAY, wait_first=False, logger=logger)
def run_daily():
    logger.debug("Running daily callbacks")
    for func in SchedulerRegistry._d
... [7563 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -niE 'week (entry|entries|meal)' docs/spec/product/cooking/meal-plan/planner-pages.md docs/spec/product/cooking/meal-plan/entries-and-copies.md | cut -c1-250; grep -rnE '\b(locale|language)\b' mealie/db/models | head
````
<details><summary>result, 3844 chars</summary>

````
docs/spec/product/cooking/meal-plan/planner-pages.md:25:After adding, changing, moving, randomizing or removing a meal, the planner reads the shown range again, week meals included, instead of assuming the result.
docs/spec/product/cooking/meal-plan/planner-pages.md:87:#### Days mode counts the hidden week meals
docs/spec/product/cooking/meal-plan/planner-pages.md:91:#### Week meals survive a change of the first day
docs/spec/product/cooking/meal-plan/planner-pages.md:93:Week meals are grouped by their own dates.
docs/spec/product/cooking/meal-plan/planner-pages.md:94:After the household changes its first day of the week, earlier week meals still appear, as a week section without days.
docs/spec/product/cooking/meal-plan/planner-pages.md:134:#### Cooking It Today turns a week meal into today's
docs/spec/product/cooking/meal-plan/planner-pages.md:136:On the view page every week meal, recipe or note, has a "Cooking It Today" button that moves it from the week to a day entry dated today.
docs/spec/product/cooking/meal-plan/planner-pages.md:198:It is offered in Weeks mode, and in Days mode only when the dialog was opened on a week meal.
docs/spec/product/cooking/meal-plan/planner-pages.md:203:Week meals are not marked, and meals are loaded from one month before to two months after the month in view.
docs/spec/product/cooking/meal-plan/planner-pages.md:214:A week meal is matched only by rules for all days.
docs/spec/product/cooking/meal-plan/planner-pages.md:252:It is disabled when none of the shown meals has a recipe, and in Days mode week meals are not included.
docs/spec/product/cooking/meal-plan/planner-pages.md:272:#### Weekday rules warn about week meals
docs/spec/product/cooking/meal-plan/entries-and-copies.md:38:### Week entries are opt-in for API clients
docs/spec/product/cooking/meal-plan/entries-and-copies.md:40:A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.
docs/spec/product/cooking/meal-plan/entries-and-copies.md:65:If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry.
docs/spec/product/cooking/meal-plan/entries-and-copies.md:78:With include_week_entries, a week entry that started before start_date but ends on or after it is included.
docs/spec/product/cooking/meal-plan/entries-and-copies.md:99:A week entry is copied when its week starts in the stretch and stays a week entry.
docs/spe
... [1344 more characters]
````
</details>

I've read the rules that apply and I'm writing the spec entry now. The main catch is that "the coming week" has to follow each household's own first day of the week.


**12. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("""## Rules

### What acts on the plan
""","""As somebody who eats at home but seldom opens the app I want the coming week's meals sent to me, so that I know what is planned before the week gets busy.

## Rules

### What acts on the plan
""")
rep("""#### Planned recipes enter the recipe history
""","""#### Every member gets the coming week by e-mail

Every Sunday at 18:00, in the server's time zone, each member of a household gets an e-mail at their account's address with the household's meal plan for the coming week.
The coming week is the household's week, from its first day of the week, that begins on that Sunday or else next after it.
The mail lists the day entries of those seven days and the week entries that cover any of them, each with its recipe name or title, and says so when nothing is planned.
It is in English, because the product stores no language for a person or a household.
There is no switch for it: households that existed before get it too.
Nobody gets it twice for the same week, also after a restart.
Without configured e-mail nothing is sent, and a mail that fails for one member does not hold back the others.

#### Planned recipes enter the recipe history
""")
rep("Webhooks and the recipe history read the plan in the background.","Webhooks, the recipe history and the weekly mail read the plan in the background.")
open(p,'w').write(s)
EOF
git diff --stat; wc -c docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md; ls .githooks scripts 2>/dev/null; grep -rln 'docs/spec' .github scripts dev 2>/dev/null | head
````
<details><summary>result, 199 chars</summary>

````
 .../product/cooking/meal-plan/feed-webhooks-and-history.md | 14 +++++++++++++-
 1 file changed, 13 insertions(+), 1 deletion(-)
10293 docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
````
</details>

**13. Bash** 
````
grep -n -A25 -i 'writing style' CONTRIBUTING.md | head -50; git diff; git branch --show-current
````
<details><summary>result, 4628 chars</summary>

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
diff --git a/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md b/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
index 186554b..36b01cb 100644
--- a/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
+++ b/docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md
@@ -14,6 +14,8 @@ As a flat
... [2128 more characters]
````
</details>

**14. Bash** 
````
git commit -q -am "docs: add the weekly meal plan e-mail to the spec

The owner wants each household member to get the meal plan of the coming week by e-mail on Sunday evenings.

Code: none (follows)
````
<details><summary>result, 71 chars</summary>

````
b45af87 docs: add the weekly meal plan e-mail to the spec
21f5e4c Start
````
</details>

I added the weekly e-mail to the spec and committed it on `change` with `Code: none (follows)`. No code has changed. The new text is in `docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md`.

These points go beyond your request, so check them before the code is written. All are under **Every member gets the coming week by e-mail**:

1. **No off switch:** every household gets it, existing ones too, so people start receiving mail after the update.
2. **Which week:** it follows the household's first day of the week. With Sunday (the default), it covers that Sunday to Saturday. With Wednesday, Monday and Tuesday are not in it. If you meant Monday to Sunday for everyone, that needs an exception to **Weeks start on the household's first day**.
3. **English only:** the product stores no language for a person or a household.
4. **Time:** Sunday at 18:00 in the server's time zone.
5. **Empty plan:** the mail still goes out and says that nothing is planned.
6. **Failures:** nothing is sent without configured e-mail, one failed mail doesn't stop the others, and nobody gets the same week twice.

I also added a goal for this under **Goals** in the same file, and added the weekly mail to the sentence under **Scheduled work on the plan**. No decisions changed.
