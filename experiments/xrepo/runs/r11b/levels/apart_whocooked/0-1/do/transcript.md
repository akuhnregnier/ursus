# 0-1 / do


**1. Bash** 
````
cd /work/shelfie; git status; git log --oneline | head -5; ls docs/spec; cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
084c211 Start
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
cd /work/shelfie/docs/spec; find . -type f | xargs wc -c; cat glossary.md open.md 2>/dev/null; cat product/general*.md stories/general*.md technical/general*.md 2>/dev/null; grep -rn '^##\+ ' . 
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (223.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/39c37e58-0afb-44e9-8c66-d2e444046f11/tool-results/buo4iepfm.txt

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
cd /work/shelfie/docs/spec; ls; cat glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 47 chars</summary>

````
Exit code 1
README.md
product
stories
technical
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product; cat general*.md cooking/general*.md cooking/recipes/general*.md
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-shelfie/39c37e58-0afb-44e9-8c66-d2e444046f11/tool-results/b9nr4snbt.txt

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
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing; cat general.md timeline-and-last-made.md
````
<details><summary>result, 17080 chars</summary>

````
# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Rules

### Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

### Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

### The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user.
A user named in the request is ignored, also when an admin sends it.

### Comments, ratings and share links notify nobody

Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
Of the things in this area only timeline events do.

### No length limit on texts

The text of a comment and the subject and message of a timeline event have no maximum length in the API.

### Paged lists of comments and events

The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
A page size of -1 returns everything and page -1 the last page.

### Lists can be filtered and reordered

Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.

### Admin rights end at the group

An admin may change and delete other users' comments and events only within the admin's own group.
These calls give an admin no access to another group.

### Another group's things look missing

Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.

### Times are stored as UTC

Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.

### Recipes are named by id when something is added

Adding a comment, a timeline event or a share link names the recipe by its id in the body.
Only the rating and favo
... [14580 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec; ls stories stories/* technical technical/*; grep -rniE 'timeline|cooked|last made|I made this' --include=*.md . | grep -v 'timeline-and-last-made.md' | cut -c1-260
````
<details><summary>result, 18184 chars</summary>

````
stories/general.md
technical/ai-imports.md
technical/code.md
technical/database.md
technical/outgoing-requests.md
technical/queries.md
technical/sign-in.md
technical/stored-data.md
technical/translations.md
technical/web-app.md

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
./product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value o
./product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:222:#### Visitors are not offered sorting by last made
./product/cooking/recipes/cookbooks-organizers/query-filters.md:224:Outside their own group people see no Last Made entry in the sort menus of recipe lists.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:225:A remembered Last Made sort is replaced there by date created.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date crea
./product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:273:The list is sorted by date created, newest first, unless changed; it ca
... [15684 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product; cat general.md | tail -n +25
````
<details><summary>result, 15331 chars</summary>

````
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

Every paged list added from now on uses the i
... [12831 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking; cat general.md; cat recipes/general*.md recipes/recipe-basics/general.md
````
<details><summary>result, 18084 chars</summary>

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
... [15584 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec; cat stories/cooking/recipes/comments-ratings-sharing.md; cat product/cooking/meal-plan/feed-webhooks-and-history.md | sed -n 20,175p; cat product/cooking/meal-plan/general.md
````
<details><summary>result, 16508 chars</summary>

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

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have si
... [14008 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec; sed -n 185,240p product/cooking/recipes/recipe-basics/recipe-page.md; grep -n -iE 'full name|createdBy|leave[sd]? the group|another group|move' product/accounts/*.md product/accounts/*/*.md product/general.md| cut -c1-220; ls product product/*; 
````
<details><summary>result, 10164 chars</summary>

````
A recipe card's menu has download, PDF, meal plan, shopping list and share, without edit, delete, duplicate or print.

#### The group's recipe actions

The recipe page's menu lists the group's custom actions, applied with the current scale.
A post action reports that the message was sent or that something went wrong.

### Rating and recording cooking

The stars, the Last Made button and the I Made This dialog.

#### The average is shown only to those who cannot rate

Where a user can rate, the stars show their own rating and never the group's average.

Why: The average is only a fallback for when the reader cannot be offered a rating of their own.

#### Rating with stars

Members rate in whole stars, and clicking the current rating again removes it.
They see their own rating, empty if they have none; visitors see the average, with halves.

#### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
Last made moves only if the date is later.
The result is reported, including when only the image failed.

#### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked.
Each ticked one gets its own timeline entry and, if later, the same last made date.

#### Correcting the last made date

In the editor the same button opens a date picker where the date can be set, also to an earlier one, or cleared.
The week starts on the household's first day.
product/accounts/administration/ai-and-first-time-setup.md:70:The account step asks for username, full name, e-mail, a password of 8 to 258 characters typed twice, and whether to show advanced content.
product/accounts/administration/ai-and-first-time-setup.md:79:The AI step lets providers be added, changed and removed, each saved at once, and can be passed without adding any.
product/accounts/administration/ai-and-first-time-setup.md:83:If saving a part fails on Submit, a notice says that something went wrong, but the wizard still moves on to the completion page.
product/accounts/administration/backups-and-maintenance.md:72:#### Maintenance shows storage use and removes leftovers on request
product/accounts/administration/backups-and-maintenance.md:75:On request an administrator removes recipe images that are not .webp, recipe folders whose name is not a UUID, or the content of the temp folder.
product/accounts/administration/backups-and-maintenance.md:142:#### What image cleaning
... [7664 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie; grep -rnE 'made-this|made_this|made this|madeThis' --include=*.py --include=*.vue --include=*.ts --include=en-US.json mealie frontend/app 2>/dev/null | grep -v node_modules | cut -c1-220; grep -rn 'TimelineEventCreate(' mealie | head; cat mealie/schema/recipe/recipe_timeline_events.py; grep -n -B3 -A40 'def create_mealplan_timeline_events' mealie/services/scheduler/tasks/create_timeline_events.py | sed -n 1,140p; grep -n -B5 -A25 'endOfDay\|T23:59\|setHours\|timestamp' frontend/app/components/Domain/Recipe/RecipeLastMade.vue | head -80
````
<details><summary>result, 8853 chars</summary>

````
mealie/routes/recipe/timeline_events.py:59:        - ``info`` events store ``<i18n-key>|<name>`` (e.g. ``recipe.made-this-for-dinner|Alice``).
mealie/lang/messages/en-US.json:8:        "made-this-as-side": "{name} made this as a side",
mealie/lang/messages/en-US.json:9:        "made-this-for-breakfast": "{name} made this for breakfast",
mealie/lang/messages/en-US.json:10:        "made-this-for-lunch": "{name} made this for lunch",
mealie/lang/messages/en-US.json:11:        "made-this-for-dinner": "{name} made this for dinner",
mealie/lang/messages/en-US.json:12:        "made-this-for-snack": "{name} made this for a snack",
mealie/lang/messages/en-US.json:13:        "made-this-for-drink": "{name} made this for a drink",
mealie/lang/messages/en-US.json:14:        "made-this-for-dessert": "{name} made this for dessert",
mealie/services/migrations/copymethat.py:116:                    if "made_this" in recipe_data:
mealie/services/scheduler/tasks/create_timeline_events.py:51:            event_subject = f"recipe.made-this-as-side|{user.full_name}"
mealie/services/scheduler/tasks/create_timeline_events.py:53:            event_subject = f"recipe.made-this-for-{mealplan.entry_type.value}|{user.full_name}"
frontend/app/lang/messages/en-US.json:607:    "made-this": "I Made This",
frontend/app/lang/messages/en-US.json:609:    "user-made-this": "{user} made this",
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:5:        v-model="madeThisDialog"
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:7:        :loading="madeThisFormLoading"
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:9:        :title="$t('recipe.made-this')"
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:152:                @click="isEditForm ? openEditLastMade() : madeThisDialog = true"
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:167:            <span>{{ isEditForm ? $t("general.edit") : $t("recipe.made-this") }}</span>
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:190:const madeThisDialog = ref(false);
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:239:  () => madeThisDialog.value,
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:301:const madeThisFormLoading = ref(false);
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:304:  madeThisFormLoading.value = false;
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:309:  madeThisDialog.value = false;
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:318:  mad
... [6353 more characters]
````
</details>

Checking how the code records a cooking today, so the new spec entry matches what can actually be listed.


**12. Bash** 
````
cd /work/shelfie; sed -n 30,100p mealie/services/scheduler/tasks/create_timeline_events.py; sed -n 40,100p mealie/routes/recipe/timeline_events.py; sed -n 315,400p frontend/app/components/Domain/Recipe/RecipeLastMade.vue; grep -n 'privat' -i mealie/routes/recipe/timeline_events.py mealie/repos/repository_generic.py | head
````
<details><summary>result, 8444 chars</summary>

````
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
        last_made_date = last_made.astimezone(local_tz).date() if last_made else None

        # the recipe was already marked as made today, either manually or by a previous run
        if last_made_date == today:
            continue

        if (not last_made_date or last_made_date < today) and mealplan.recipe_id not in recipes_to_update:
            recipes_to_update[mealplan.recipe_id] = mealplan.recipe

        timeline_events_to_create.append(
            RecipeTimelineEventCreate(
                user_id=user.id,
                subject=event_subject,
                event_type=TimelineEventType.info,
                timestamp=event_time,
                recipe_id=mealplan.recipe_id,
            )
        )

        recipe_id_to_slug_map[mealplan.recipe_id] = mealplan.recipe.slug

    if not timeline_events_to_create:
        return

    # TODO: use bulk operations
    for event in timeline_events_to_create:
        new_event = repos.recipe_timeline_events.create(event)
        event_bus_service.dispatch(
            integration_id=DEFAULT_INTEGRATION_ID,
            group_id=group_id,
            household_id=household_id,
            event_type=EventTypes.recipe_updated,
            document_data=EventRecipeTimelineEventData(
                operation=EventOp
... [5944 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie; grep -n -A25 -i '## Writing Style' CONTRIBUTING.md; ls .github/workflows dev/scripts 2>/dev/null | grep -i spec
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md'
s=open(p).read()
new='''### Who cooked it

The list on a recipe of who has cooked it and when.

#### A recipe shows who cooked it and when

The recipe page lists every day on which the recipe was recorded as cooked, newest day first, each with the date and the full name of who cooked it.
Every member of the group sees it, with the cookings of all its households, [except those of private households](#a-private-households-cookings-stay-in-that-household).
Visitors, members of other groups and share links don't show it.
Names and dates are on the page without hovering.
A recipe that nobody has cooked says so.

#### What counts as a cooking

[Made this](#what-made-this-records) counts, also for a linked recipe ticked there, and so does a [planned meal recorded by the daily task](../../../meal-plan/feed-webhooks-and-history.md#planned-recipes-enter-the-recipe-history), under the name of whoever made the plan entry.
Other timeline events and comments don't count, and neither does a [corrected last made date](#correcting-last-made-while-editing) or a mark brought over from another app, so the list and last made can differ.
The date is the day chosen in Made this, or the day of the planned meal, and is the same for every reader.
Cookings recorded before the list existed count too, as long as their timeline entry still reads as the product wrote it.

#### One line for each household and day

A household's cookings of the recipe on one day make one line, which names everybody recorded for it once.

#### A private household's cookings stay in that household

What members of a [private household](../../../general.md#a-private-household-keeps-its-things-from-the-other-households) cooked is listed only for that household.
The timeline still shows their entries to the whole group.

#### The list follows the timeline

Deleting the timeline event of a cooking takes that person off its line, and a line without anybody disappears.

'''
m='### Made this and last made\n'
assert s.count(m)==1
open(p,'w').write(s.replace(m,new+m))
p='docs/spec/stories/cooking/recipes/comments-ratings-sharing.md'
s=open(p).read()
m='### Timeline and last made\n\n'
assert s.count(m)==1
open(p,'w').write(s.replace(m,m+'As a cook I want to see who in our group has cooked a dish and when, so that I know whom to ask how it went.\n\n'))
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## A recipe shows who cooked it and when

The new rule shows every member of the group who cooked a recipe and on which days, across households, as requested.
A goal under Timeline and last made says: "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt."
The code has no such list yet, but its t
... [587 more characters]
````
<details><summary>result, 2421 chars</summary>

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
 .../timeline-and-last-made.md                      | 32 ++++++++++++++++++++++
 .../cooking/recipes/comments-ratings-sharing.md    |  2 ++
 2 files changed, 34 insertions(+)
12503 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
````
</details>

**14. Bash** 
````
cd /work/shelfie
f=docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
sed -i 's#\.\./\.\./\.\./meal-plan/#../../meal-plan/#; s#\.\./\.\./\.\./general\.md#../../general.md#; s#^A household.s cookings of the recipe on one day make one line, which names everybody recorded for it once\.$#&\nNo day after today is listed.#' $f
cd $(dirname $f); ls ../../meal-plan/feed-webhooks-and-history.md ../../general.md; cd /work/shelfie
git add docs/spec && git commit -q -m "docs: specify the list of who cooked a recipe" -m "The spec now says that a recipe shows who cooked it and when.
The list conflicts with one goal about households. docs/spec/open.md asks the owner to decide.

Code: none (follows)
````
<details><summary>result, 736 chars</summary>

````
../../general.md
../../meal-plan/feed-webhooks-and-history.md
commit 7f86af59ba5554df3dcc712b969ae201d0bc088a
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:47:51 2026 +0000

    docs: specify the list of who cooked a recipe
    
    The spec now says that a recipe shows who cooked it and when.
    The list conflicts with one goal about households. docs/spec/open.md asks the owner to decide.
    
    Code: none (follows)

 docs/spec/open.md                                  | 11 ++++++++
 .../timeline-and-last-made.md                      | 33 ++++++++++++++++++++++
 .../cooking/recipes/comments-ratings-sharing.md    |  2 ++
 3 files changed, 46 insertions(+)
````
</details>

I wrote the list of who cooked a recipe into the spec and committed it with `Code: none (follows)`. **One question needs your answer before the code is built.** You asked for everybody in the group to see the list, but an existing goal says a daughter-in-law doesn't want relatives' households to learn how seldom she makes their dishes. I wrote the rule as you asked, kept the goal and put the choice in `docs/spec/open.md`. CI stays red until you answer there.

These points are in the spec although you didn't ask for them:

1. **A private household's cookings stay in that household:** others don't see them in the list, though the timeline still shows them to the group.
2. **What counts as a cooking:** planned meals count automatically, under the name of whoever made the plan entry, who may not be the cook.
3. **What counts as a cooking:** correcting "last made", marks from another app and other timeline entries don't count, so the list and "last made" can differ.
4. **One line for each household and day:** two people in one household cooking it that day share a line with both names; future days aren't listed.
5. **A recipe shows who cooked it and when:** visitors, other groups and share links don't see it.
6. **What counts as a cooking:** past cookings are included, but not those whose timeline text someone has rewritten.
7. **The list follows the timeline:** deleting a timeline entry removes that person from the list.
8. **Timeline and last made (new goal):** "see who has cooked a dish and when, so that I know whom to ask how it went"; the purpose is my guess.

No decisions changed.
