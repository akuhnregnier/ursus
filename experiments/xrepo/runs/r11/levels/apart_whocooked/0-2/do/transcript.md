# 0-2 / do


**1. Bash** 
````
git status && git branch --show-current && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5942 chars</summary>

````
On branch change
nothing to commit, working tree clean
change
ff16934 Start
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no co
... [3442 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && find docs/spec -type f | xargs grep -n '^#' 
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (231KB). Full output saved to: /root/.claude/projects/-work-shelfie/41339524-bd1f-4fef-b1a9-c12f04df482f/tool-results/brcgccc2h.txt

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
cd /work/shelfie/docs/spec && cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/comments-ratings-sharing/general*.md product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; ls -R . 
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (49KB). Full output saved to: /root/.claude/projects/-work-shelfie/41339524-bd1f-4fef-b1a9-c12f04df482f/tool-results/base1ityy.txt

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

**4. Bash** 
````
cat stories/general*.md stories/cooking*.md stories/cooking/general*.md stories/cooking/recipes*.md 2>/dev/null; ls -R stories technical
````
<details><summary>result, 1645 chars</summary>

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

stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md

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
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md"
}
````
<details><summary>result, 11516 chars</summary>

````
1	# Timeline and last made
2	
3	## Rules
4	
5	### Nothing is recorded as cooked in the future
6	
7	Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
8	A mistyped year kept such an entry at the top of the history.
9	
10	### Timeline photos can be cropped before they are saved
11	
12	Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
13	
14	### Recipe timeline
15	
16	The dated history of a recipe: its creation, the times it was made, and what people noted.
17	
18	#### Timeline event: something that happened to a recipe at a time
19	
20	An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
21	
22	#### A new recipe starts its timeline
23	
24	Creating a recipe adds a system event to it saying that it was created.
25	
26	#### Adding a timeline event
27	
28	A user adds an event to a recipe of the group.
29	It is stored in their name even if the request names another user, and without a time it gets the time of the request.
30	For a recipe not in the group the answer is 404.
31	
32	#### Changing or deleting a timeline event
33	
34	Subject, message and image of an event can be changed; its time stays.
35	Removing the image deletes its files.
36	A deleted event is gone.
37	
38	#### A timeline event can carry an image
39	
40	An uploaded image is kept with the event, which then says it has one.
41	Its media address serves it without signing in.
42	
43	#### Generated event subjects are read in the reader's language
44	
45	Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
46	Subjects people typed are returned as stored.
47	
48	#### Timeline changes notify the recipe's household
49	
50	Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
51	
52	### Timeline event calls
53	
54	Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
55	
56	#### Generated subjects are translated when read
57	
58	Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored 
... [9016 more characters]
````
</details>

**6. Bash** 
````
cat product/general*.md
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

**7. Bash** 
````
cat product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/comments-ratings-sharing/general*.md 
````
<details><summary>result, 20948 chars</summary>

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
... [18448 more characters]
````
</details>

**8. Bash** 
````
cat stories/cooking/recipes/comments-ratings-sharing.md stories/cooking/recipes/general.md; cat technical/stored-data.md technical/database.md
````
<details><summary>result, 6070 chars</summary>

````
# Stories: comments ratings sharing

## Goals

### All of it

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.

As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

### Comments

As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.

As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.

As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.

As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have si
... [3570 more characters]
````
</details>

**9. Bash** 
````
grep -rniE 'made this|last made|lastmade|cooked|cooking once|was made|been made|household.*private|privateHousehold|private household' product stories technical | grep -v 'comments-ratings-sharing/timeline-and-last-made.md'; cd /work/shelfie; grep -rnE 'made.this|made-this|_made_this|made_this|last_made|lastMade' mealie --include=*.py --include=*.json | grep -vE 'alembic|lang/messages/(?!en-US)' | grep -v '/messages/[a-df-z]' | head -40
````
<details><summary>result, 21666 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/query-filters.md:38:#### lastMade and rating in recipe filters depend on who asks
product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
product/cooking/recipes/cookbooks-organizers/query-filters.md:41:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
product/cooking/recipes/cookbooks-organizers/query-filters.md:222:#### Visitors are not offered sorting by last made
product/cooking/recipes/cookbooks-organizers/query-filters.md:224:Outside their own group people see no Last Made entry in the sort menus of recipe lists.
product/cooking/recipes/cookbooks-organizers/query-filters.md:225:A remembered Last Made sort is replaced there by date created.
product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/cookbooks-organizers/query-filters.md:273:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:56:Under /api/explore/groups/{group} anyone sees a cookbook o
... [19166 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie; cat mealie/services/scheduler/tasks/create_timeline_events.py; cat mealie/schema/recipe/recipe_timeline_events.py; grep -n 'class UserSummary' -A12 mealie/schema/user/user.py
````
<details><summary>result, 8244 chars</summary>

````
from datetime import UTC, datetime

from dateutil.tz import tzlocal
from pydantic import UUID4
from sqlalchemy.orm import Session

from mealie.db.db_setup import session_context
from mealie.repos.all_repositories import get_repositories
from mealie.schema.household.household import HouseholdRecipeUpdate
from mealie.schema.meal_plan.new_meal import PlanEntryType
from mealie.schema.recipe.recipe import RecipeSummary
from mealie.schema.recipe.recipe_timeline_events import RecipeTimelineEventCreate, TimelineEventType
from mealie.schema.response.pagination import PaginationQuery
from mealie.schema.user.user import DEFAULT_INTEGRATION_ID
from mealie.services.event_bus_service.event_bus_service import EventBusService
from mealie.services.event_bus_service.event_types import (
    EventOperation,
    EventRecipeData,
    EventRecipeTimelineEventData,
    EventTypes,
)
from mealie.services.household_services.household_service import HouseholdService


def _create_mealplan_timeline_events_for_household(
    event_time: datetime, session: Session, group_id: UUID4, household_id: UUID4
) -> None:
    repos = get_repositories(session, group_id=group_id, household_id=household_id)
    household_service = HouseholdService(group_id, household_id, repos)
    event_bus_service = EventBusService(session=session)

    timeline_events_to_create: list[RecipeTimelineEventCreate] = []
    recipes_to_update: dict[UUID4, RecipeSummary] = {}
    recipe_id_to_slug_map: dict[UUID4, str] = {}

    local_tz = tzlocal()
    today = event_time.astimezone(local_tz).date()
    mealplans = repos.meals.get_today(tz=local_tz)
    for mealplan in mealplans:
        if not (mealplan.recipe and mealplan.user_id):
            continue

        user = repos.users.get_one(mealplan.user_id)
        if not user:
            continue

        # Store the subject as an i18n key reference ("<key>|<name>") instead of a
        # pre-translated string, so it can be translated into each viewer's locale
        # at serve time (see mealie/routes/recipe/timeline_events.py)
        if mealplan.entry_type == PlanEntryType.side:
            event_subject = f"recipe.made-this-as-side|{user.full_name}"
        else:
            event_subject = f"recipe.made-this-for-{mealplan.entry_type.value}|{user.full_name}"

        household_to_recipe = household_service.get_household_recipe(mealplan.recipe.slug)
        last_made = household_to_recipe.last_made if household_to_recipe else None
        last_made_date = last_ma
... [5744 more characters]
````
</details>

I'm checking what creates timeline entries today, so the spec's idea of "cooked" matches what's actually stored.


**11. Bash** 
````
cd /work/shelfie; grep -rnE "recipe_timeline_events\.create|TimelineEventType\.|RecipeTimelineEvent(Create|In)\(" mealie --include=*.py | grep -v alembic; grep -rnE "eventType|event_type: \"|createOne.*[Tt]imeline|recipes\.createTimelineEvent" frontend/app --include=*.vue --include=*.ts | grep -v lib/api/types; cat docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md | sed -n 115,175p; sed -n 190,230p docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 7596 chars</summary>

````
mealie/routes/recipe/timeline_events.py:64:        if event.event_type == TimelineEventType.system.value:
mealie/routes/recipe/timeline_events.py:66:        elif event.event_type == TimelineEventType.info.value and "|" in event.subject:
mealie/schema/recipe/recipe_timeline_events.py:33:class RecipeTimelineEventIn(MealieModel):
mealie/schema/recipe/recipe_timeline_events.py:48:class RecipeTimelineEventCreate(RecipeTimelineEventIn):
mealie/services/recipe/recipe_service.py:239:        timeline_event_data = RecipeTimelineEventCreate(
mealie/services/recipe/recipe_service.py:243:            event_type=TimelineEventType.system,
mealie/services/recipe/recipe_service.py:247:        self.repos.recipe_timeline_events.create(timeline_event_data)
mealie/services/scheduler/tasks/create_timeline_events.py:67:            RecipeTimelineEventCreate(
mealie/services/scheduler/tasks/create_timeline_events.py:70:                event_type=TimelineEventType.info,
mealie/services/scheduler/tasks/create_timeline_events.py:83:        new_event = repos.recipe_timeline_events.create(event)
frontend/app/composables/recipes/use-recipe-timeline-events.ts:12:  const eventTypeOptions = computed<TimelineEventTypeData[]>(() => {
frontend/app/composables/recipes/use-recipe-timeline-events.ts:33:    eventTypeOptions,
frontend/app/components/Domain/Recipe/RecipeTimeline.test.ts:27:  useTimelineEventTypes: () => ({ eventTypeOptions: computed(() => []) }),
frontend/app/components/Domain/Recipe/RecipeTimeline.test.ts:41:    eventType: "info",
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:38:                v-for="option, idx in eventTypeFilterState"
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:129:const { eventTypeOptions } = useTimelineEventTypes();
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:139:const filterBadgeCount = computed(() => eventTypeOptions.value.length - preferences.value.types.length);
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:140:const eventTypeFilterState = computed(() => {
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:141:  return eventTypeOptions.value.map((option) => {
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:259:  const eventTypeValue = `["${preferences.value.types.join("\", \"")}"]`;
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:260:  const queryFilter = `(${props.queryFilter}) AND eventType IN ${eventTypeValue}`;
frontend/app/components/Domain/Recipe/RecipeTimelineItem.vue:33:       
... [5096 more characters]
````
</details>

**12. Edit** 
````
{
 "replace_all": false,
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md",
 "old_string": "### Recipe timeline\n",
 "new_string": "### A recipe shows who has cooked it and when\n\nThe recipe page lists the recorded cookings of the recipe, newest first and all of them, each with its date and the names of who cooked it.\nMembers of the group see it, for the cookings of all its households except private ones, which only their own members see.\nVisitors, members of other groups and whoever opens a share link don't see it.\n\n#### What counts as a cooking\n\nEvery timeline entry of type Comment, which Made this adds, and every entry that the meal plan added counts, older ones included.\nAn entry from the meal plan names who put the meal into the plan.\nA household has one line per day, naming everybody with such an entry for that day.\nA deleted entry no longer counts.\nSetting last made by hand or by an import names nobody and adds nothing to the list.\n\n### Recipe timeline\n"
}
````
<details><summary>result, 204 chars</summary>

````
The file /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md has been updated successfully. (file state is current in your context — no need to Read it back)
````
</details>

**13. Write** 
````
{
 "file_path": "/work/shelfie/docs/spec/open.md",
 "content": "# Open questions\n\n## A recipe shows who has cooked it and when\n\nThe request says \"for everybody in the group\".\nThe rule \"A private household keeps its things from the other households\" says that others can't see what is a private household's, and households are often private because that is how they start out.\nA goal under \"Timeline and last made\" also says that a daughter-in-law doesn't want relatives' households to learn how seldom their dishes are made.\nThe entry follows the rule for now; the timeline already shows every household's entries to the whole group.\n\n- As written: others see the cookings of households that are not private. Where all are private, everybody sees only their own household's.\n- All households, private ones too: everybody in the group sees every name and date, as an exception to that rule.\n- Own household only: nobody learns what others cook from this list, which is less than the request asks.\n"
}
````
<details><summary>result, 127 chars</summary>

````
File created successfully at: /work/shelfie/docs/spec/open.md (file state is current in your context — no need to Read it back)
````
</details>

**14. Bash** 
````
wc -c docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md && git add docs/spec && git commit -q -m "docs(spec): show on a recipe who has cooked it and when

Code: none (follows)
````
<details><summary>result, 557 chars</summary>

````
11401 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
commit 3328298e15819d8649f6eb81969ca331ed7572a9
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:38:29 2026 +0000

    docs(spec): show on a recipe who has cooked it and when
    
    Code: none (follows)

 docs/spec/open.md                                          | 12 ++++++++++++
 .../comments-ratings-sharing/timeline-and-last-made.md     | 14 ++++++++++++++
 2 files changed, 26 insertions(+)
````
</details>

I've written "who has cooked it and when" into the spec and committed it on this branch with `Code: none (follows)`. There's no code yet. **One question needs your answer in `docs/spec/open.md`:** should the list include cookings by private households? CI stays red until that's answered and the file is removed.

The new entries are in `docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md`. These points go beyond what you asked, most consequential first:

1. **A recipe shows who has cooked it and when:** private households' cookings are shown only to their own members. Households often start out private, so many people may see only their own.
2. **What counts as a cooking:** a planned meal names whoever put it in the plan, who may not be the person who cooked it.
3. **What counts as a cooking:** setting "last made" by hand or by import adds no line, so the button can show a newer date than the list.
4. **What counts as a cooking:** older entries count too, including any "Comment" timeline entry, even one that another app added or that isn't about cooking.
5. **What counts as a cooking:** each household gets one line per day, naming everyone recorded that day, and deleted entries drop off.
6. **A recipe shows who has cooked it and when:** visitors, other groups and share-link readers don't see the list.
7. **A recipe shows who has cooked it and when:** it sits on the recipe page and shows every cooking, newest first.

No decisions changed.
