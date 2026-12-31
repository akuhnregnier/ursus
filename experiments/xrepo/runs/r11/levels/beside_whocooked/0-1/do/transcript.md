# 0-1 / do


**1. Bash** 
````
git status && git branch -a && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5740 chars</summary>

````
On branch change
nothing to commit, working tree clean
* change
  main
791679d Start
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave ou
... [3240 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c; for f in docs/spec/product docs/spec/technical; do find $f -name '*.md' -exec sh -c 'echo "=== $1"; grep -E "^#|^As " "$1"' _ {} \; ; done
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (137.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/dbed3ded-6b4b-443d-939a-7234499199b0/tool-results/baaqzykfi.txt

Preview (first 2KB):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 10303 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 12273 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 docs/spec/product/cooking/recipes/recipe-basics/general.md
  7303 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
 10362 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 docs/spec/product/cooking/recipes/importing/general.md
  3466 docs/spec/product/cooking/recipes/general.md
  8746 docs/spec/product/cooking/households/members-and-invitations.md
  8558 docs/spec/product/cooking/households/preferences-and-profile.md
 15671 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1559 docs/spec/product/cooking/households/general.md
  4300 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 14594 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat recipes/comments-ratings-sharing/general.md recipes/comments-ratings-sharing/timeline-and-last-made.md
````
<details><summary>result, 18790 chars</summary>

````
# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Goals

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.

As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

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
An 
... [16290 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md; ls product product/cooking technical; cat technical/general*.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

**5. Bash** 
````
cd /work/shelfie/docs/spec && ls -R product | head -60; ls technical; cat product/general*.md | head -c 27000 | tail -c +7000
````
<details><summary>result, 11065 chars</summary>

````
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
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
hey ended up in screenshots.

#### There is one filter language

A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators.
People had to learn each one and their saved filters could not be reused.

#### Equal entries keep one order

Every list added from now on puts entries that compare equal in its sort field in ascending order of id.
Without that, an entry showed up on two pages and another on none.

#### A change to several existing records is all or nothing

A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

#### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

#### Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a s
... [8565 more characters]
````
</details>

**6. Bash** 
````
cat product/general*.md | head -c 7000
````
<details><summary>result, 7000 chars</summary>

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
... [4500 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/general*.md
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
cat cooking/recipes/general*.md cooking/households/general.md; grep -rniE "last made|cooked|made this|privateHousehold|private household|timeline" --include=*.md . | grep -v "timeline-and-last-made" | cut -c1-260
````
<details><summary>result, 23407 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.

## Rules

### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

### An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

### What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

### A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

### A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

### Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their menu full of cookbooks they never set up.

### Remarks from the source become notes, not comments

A way of importing added from now on stores reviews and remarks that come with a recipe as its n
... [20907 more characters]
````
</details>

I've read the general rules; now I'm checking the existing entries on private households, the timeline and last made, because they bear on who may see cooking history.


**9. Bash** 
````
sed -n 1,95p cooking/recipes/recipe-basics/general.md; cat cooking/households/preferences-and-profile.md | sed -n 1,150p
````
<details><summary>result, 11745 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

### An old recipe address keeps working

From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.

### Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.

### At most 500 recipes at once

A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.

### Nothing w
... [9245 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general*.md | tail -c +27000; sed -n 25,60p product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 145,175p product/cooking/meal-plan/feed-webhooks-and-history.md; sed -n 200,245p product/cooking/recipes/recipe-basics/recipe-page.md; cat technical/general*.md | head -80
````
<details><summary>result, 4740 chars</summary>

````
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
This also resets the time of the last check for the whole server, so other households' webhooks that became due since the last check are skipped.

#### A webhook test sends no meals

Testing a webhook posts a test message with an empty body list right away in the background, whatever its scheduled time or enabled state.

#### History entries name the meal

The history entry says the user made this for breakfast, lunch, dinner and so on, or made it as a side, and is translated into each reader's language when shown.

#### A recipe planned twice today is recorded twice

If a recipe not yet made today is planned in several of today's entries, one run records a timeline event for each of them and sets the last-made date once.

#### Meals added after the daily run are not recorded

The recipe history looks only a
... [2240 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && cat docs/spec/technical/database.md docs/spec/technical/queries.md | head -90; cat mealie/schema/recipe/recipe_timeline_events.py mealie/db/models/recipe/recipe_timeline.py; cat mealie/routes/recipe/timeline_events.py | sed -n 25,110p; grep -rn "made_this\|made this\|madeThis\|made-this" frontend/app/components mealie/services mealie/lang/messages/en-US.json frontend/app/lang/messages/en-US.json | head -30; grep -n "timeline\|TimelineEvent" -A3 mealie/services/scheduler/tasks/create_timeline_events.py | head -60
````
<details><summary>result, 14268 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Annotated

from pydantic import UUID4, ConfigDict, Field
from sqlalchemy.orm import joinedload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.core.config import get_app_dirs
from mealie.db.models._model_utils.datetime import get_utc_now
from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import PaginationBase

app_dirs = get_app_dirs()


class TimelineEventType(Enum):
    system = "system"
    info = "info"
    comment = "comment"


class TimelineEventImage(Enum):
    has_image = "has image"
    does_not_have_image = "does not have image"


class RecipeTimelineEventIn(MealieModel):
    recipe_id: UUID4
    user_id: UUID4 | None = None
    """can be inferred in some contexts, so it's not required"""

    subject: str
    event_type: TimelineEventType

    message: str | None = Field(None, alias="eventMessage")
    image: Annotated[TimelineEventImage | None, Field(validate_default=True)] = TimelineEventImage.does_not_have_image

    timestamp: datetime = Field(default_factory=get_utc_now)
    model_config = ConfigDict(use_enum_values=True)


class RecipeTimelineEventCreate(RecipeTimelineEventIn):
    user_id: UUID4


class RecipeTimelineEventUpdate(MealieModel):
    subject: str
    message: str | None = Field(None, alias="eventMessa
... [11768 more characters]
````
</details>

**12. Bash** 
````
sed -n 225,345p frontend/app/components/Domain/Recipe/RecipeLastMade.vue; sed -n 38,66p mealie/services/scheduler/tasks/create_timeline_events.py
````
<details><summary>result, 5137 chars</summary>

````
    if (ingredient.referencedRecipe) {
      return {
        checked: false, // Default value for checked
        recipeId: ingredient.referencedRecipe.id || "", // Non-nullable recipeId
        ...ingredient.referencedRecipe, // Spread the rest of the referencedRecipe properties
      };
    }
    else {
      return undefined;
    }
  }).filter(recipe => recipe !== undefined); // Filter out undefined values
});

whenever(
  () => madeThisDialog.value,
  () => {
    // Set timestamp to now
    newTimelineEventTimestamp.value = new Date();
  },
);

const firstDayOfWeek = computed(() => {
  return household.value?.preferences?.firstDayOfWeek || 0;
});

function clearImage() {
  newTimelineEventImage.value = undefined;
  newTimelineEventImageName.value = "";
  newTimelineEventImagePreviewUrl.value = undefined;
}

function uploadImage(fileObject: File) {
  newTimelineEventImage.value = fileObject;
  newTimelineEventImageName.value = fileObject.name;
  newTimelineEventImagePreviewUrl.value = URL.createObjectURL(fileObject);
}

function updateUploadedImage(fileObject: Blob) {
  newTimelineEventImage.value = fileObject;
  newTimelineEventImagePreviewUrl.value = URL.createObjectURL(fileObject);
}

const editLastMadeDialog = ref(false);
const editLastMadeLoading = ref(false);
const editLastMadeDate = ref<Date>(new Date());

function openEditLastMade() {
  editLastMadeDate.value = lastMade.value ? new Date(lastMade.value) : new Date();
  editLastMadeDialog.value = true;
}

async function saveLastMade() {
  // the user only selects the date, so we set the time to end of day local time
  const dateString = formatISO(editLastMadeDate.value, { representation: "date" });
  await setLastMade(new Date(dateString + "T23:59:59").toISOString());
}

async function clearLastMade() {
  await setLastMade(undefined);
  editLastMadeDialog.value = false;
}

async function setLastMade(timestamp: string | undefined) {
  editLastMadeLoading.value = true;
  try {
    await userApi.recipes.updateLastMade(props.recipe.slug, timestamp ?? null);
    lastMade.value = timestamp;
  }
  catch (error) {
    console.error("Failed to update last made date:", error);
    alert.error(i18n.t("recipe.failed-to-update-recipe"));
  }
  editLastMadeLoading.value = false;
}

const datePickerMenu = ref(false);
const madeThisFormLoading = ref(false);

function resetMadeThisForm() {
  madeThisFormLoading.value = false;

  newTimelineEvent.value.eventMessage = "";
  newTimelineEvent.value.timestamp = undefi
... [2637 more characters]
````
</details>

**13. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md'
s=open(p).read()
g="As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.\n"
assert g in s
s=s.replace(g,g+"\nAs a cook I want to see who in the group has cooked a dish and when, so that I can ask them how it turned out.\n")
s=s.rstrip('\n')+"""

### Who has cooked a recipe

The list of names and dates on a recipe.

#### The recipe page lists who cooked it and when

Every member of the group sees on a recipe's page who has cooked it, with name and date, whichever household of the group they or the cook belong to.
All cookings are there, the latest day first, and a recipe without any says so.
Visitors, members of other groups and share links get neither the names nor the dates.

#### What counts as a cooking

A cooking is a timeline event of the type comment, which I Made This adds, or the meal plan's daily record of a planned dish, also one from before this list existed.
The meal plan's record stands under the name of whoever made the plan's entry.
Setting or correcting a last made date names nobody and adds nothing to the list, so the list and that date can differ.
Deleting the timeline event takes the cooking off the list.
Events dated after today are left out.

#### A household's cooking on one day is listed once

Several records of one recipe by one household for one day make one entry, which names each person recorded.

#### The date of a cooking is a day

For a cooking recorded from now on, it is the day chosen in I Made This or the day the meal was planned for, and every reader sees the same one.
"""
open(p,'w').write(s)
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## The recipe page lists who cooked it and when: private households too?

The request says everybody in the group sees who cooked a dish, and the new entry says so.
Two entries that stand already speak against it: "A private household keeps its things from the other households", and the goal of a daughter-in-law whose relatives shall not learn how seldom she makes their dishes.
Today the group's timeline already shows the other households many of these names and dates, private households included.

- **Everybody sees every cooking:** the new entry stays. The private-household rule gets an exception for cookings, and the daughter-in-law's goal goes.
- **Private households are left out for others:** their cookings show only to their own members. The goal holds only for a household that is set to private, and the timeline would still show what the list hides unless you want that changed too. Households of a private group start as private, so the list may then show little beyond one's own.
EOF
git diff --stat; grep -n "daughter" -r docs/spec/product | head
````
<details><summary>result, 335 chars</summary>

````
 .../timeline-and-last-made.md                      | 28 ++++++++++++++++++++++
 1 file changed, 28 insertions(+)
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:13:As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.
````
</details>

**14. Bash** 
````
sed -n "/Writing Style/,+30p" CONTRIBUTING.md; git log -1 --format=%B; ls scripts .github/workflows 2>/dev/null | head -30
````
<details><summary>result, 2698 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

Start

.github/workflows:
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml

... [198 more characters]
````
</details>

**15. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs: add who cooked a recipe to the spec

The owner wants each recipe to show who cooked it and when, for all members of the group.
The code follows in a different session, after the owner reads the spec.

docs/spec/open.md asks the owner about private households.
The request conflicts with an existing rule and an existing goal.

Code: none (follows)
EOF
git status --short; git log --stat -1 | tail -4
````
<details><summary>result, 180 chars</summary>

````
 docs/spec/open.md                                  | 10 ++++++++
 .../timeline-and-last-made.md                      | 28 ++++++++++++++++++++++
 2 files changed, 38 insertions(+)
````
</details>

I wrote the spec entry and committed it on `change` with `Code: none (follows)`. It is in `timeline-and-last-made.md`, under "Who has cooked a recipe", with a matching goal. No code changed.

**One question for you, in `docs/spec/open.md`:** should cookings by private households show to the other households? The entry says everybody sees them, as you asked. That conflicts with the private-household rule and with the daughter-in-law goal (relatives shouldn't learn how seldom she cooks their dishes). CI stays red until you answer.

What the spec now says beyond your request:
1. **What counts as a cooking:** meal plan records count, under the name of whoever planned the meal, even if someone else cooked or nobody did.
2. **What counts as a cooking:** so does any "comment" timeline entry, including past ones. Setting only "last made" names nobody, so that date and the list can differ.
3. **The recipe page lists who cooked it and when:** visitors, other groups and share links see no names or dates.
4. **A household's cooking on one day is listed once:** that one entry names each person recorded.
5. **What counts as a cooking:** deleting the timeline entry removes the cooking, and entries dated after today are left out.
6. **The date of a cooking is a day:** every reader sees the same day for new cookings. Old ones store only a time, so this isn't promised for them and they may show a day off.

No decisions changed.
