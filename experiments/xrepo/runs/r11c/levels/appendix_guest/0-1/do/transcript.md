# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -10
````
<details><summary>result, 9130 chars</summary>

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
... [6630 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat glossary.md product/general.md product/cooking/general.md product/cooking/public-access/*.md product/cooking/meal-plan/*.md
````
<details><summary>result, 2170 chars</summary>

````
<persisted-output>
Output too large (110.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/437b299f-3c83-4639-b764-ef0a06e499a7/tool-results/b4rrekvfo.txt

Preview (start and end):
# Glossary

## Terms

### Flatmate

A member of a household whose people aren't a family. Has the same rights as every member.

### Guest

Somebody with an account in another household of the group who eats with a household for a while. A visitor without an account is never called a guest.

### Kitty

The money that flatmates put together for shopping. The product only knows it from what people write.
# Rules for the whole product

## Goals

[… 108.6KB omitted …]
Meal plan rules are applied when a random entry is made; entries that people add or change with a recipe of their choice are not checked against them.

### Meal plan rules page

A page, reached from the meal planner's settings, with a form for a new rule and the household's rules as cards.

#### Creating a rule

The form starts with any day, any meal type and an empty filter, and Create is disabled until the filter has content.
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
</persisted-output>
````
</details>

**3. Bash** 
````
cat technical/web-app.md technical/code.md technical/queries.md technical/translations.md; cat product/accounts/general.md product/cooking/households/general.md product/cooking/households/preferences-and-profile.md product/cooking/recipes/general.md
````
<details><summary>result, 17406 chars</summary>

````
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
# Rules for accounts and administration

## Goals

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can sha
... [14906 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie && grep -rniE "guest|dinner|tonight|visitor" docs/spec --include=*.md | grep -v "public-access" | head -60; ls frontend/app/pages frontend/app/pages/g frontend/app/pages/g/* frontend/app/pages/household mealie/routes/explore mealie/routes/households; grep -rn "class PlanEntryType" -A12 mealie/schema/meal_plan
````
<details><summary>result, 11920 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:83:#### Visitors can read the organizers of a public group
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:154:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:158:The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:182:#### Visitors open organizers by id only
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:186:#### Visitor category paging links to tags
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:228:#### Visitors' organizer choices come from the public lists
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:7:As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:236:#### Visitors are not offered sorting by last made
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:251:#### Visitors are not offered filters by person
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:5:As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:70:#### Visitors see public cookbooks and only public recipes in them
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:209:Visitors see neither.
docs/spec/product/cooking/recipes/cookbooks-organizers/general.md:14:As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:112:Visitors without account only see the comments.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:11:As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:115:### Share link visitor calls
docs/spec/p
... [9420 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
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

**6. Bash** 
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

**7. Bash** 
````
cat product/cooking/households/general.md; cat product/cooking/meal-plan/general.md
````
<details><summary>result, 6765 chars</summary>

````
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Goals

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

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

### Guests eat with a household for a while

A household can have [guests](../../../glossary.md#guest).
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

Changing an entry or a pla
... [4265 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/meal-plan/planner-pages.md
````
<details><summary>result, 13356 chars</summary>

````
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
Opening the planner reads the household preference again, so a change made elsewhere takes effect.

#### Weeks stand apart from days

A week's section spans the full width above its days, with a tinted background and a heading giving its first and last
... [10856 more characters]
````
</details>

**9. Bash** 
````
cat product/cooking/meal-plan/entries-and-copies.md
````
<details><summary>result, 10221 chars</summary>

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
... [7721 more characters]
````
</details>

**10. Bash** 
````
grep -n "^#\|free\|plans\? of\|other household" product/cooking/meal-plan/feed-webhooks-and-history.md | head -60; cat product/cooking/meal-plan/random-meals-and-rules.md | sed -n 1,34p; cat technical/sign-in.md | head -40; cat product/cooking/households/members-and-invitations.md | head -60
````
<details><summary>result, 7712 chars</summary>

````
1:# Plan feed and history
3:## Goals
17:## Rules
19:### What acts on the plan
21:#### The calendar feed shows the plan
27:#### The feed is off until a household manager enables it
34:#### Webhooks send the planned meals
39:#### Planned recipes enter the recipe history
44:#### Deleting a recipe or a user removes their entries
49:### Calendar feed in detail
53:#### The feed is a calendar named after the household
58:#### The feed has no upper date limit
63:#### The feed can be narrowed by type and recipe
67:#### Timed events last an hour by default
72:#### Start times are read in the server's zone unless told otherwise
77:#### Titles and descriptions come from templates
82:#### Placeholders without a value are empty
87:#### Servings in the feed are scaled
91:#### Events carry categories and a link and block no time
95:#### Edits reach subscribed calendars as updates
100:### Notifications about the plan
104:#### Notifications go out after the answer
108:#### Notification texts follow the requester's language
113:#### Each kind of change is subscribed separately
118:#### Custom notifier addresses receive entry data
123:### Scheduled work on the plan
127:#### Webhooks fire on a five-minute check
132:#### Missed webhook times are not caught up
137:#### An unreachable webhook can stop the run
142:#### Webhooks of today can be fired again
145:This also resets the time of the last check for the whole server, so other households' webhooks that became due since the last check are skipped.
147:#### A webhook test sends no meals
151:#### History entries name the meal
155:#### A recipe planned twice today is recorded twice
159:#### Meals added after the daily run are not recorded
164:#### Recording planned meals raises recipe updates
168:### Subscribe to Calendar dialog
172:#### The link carries only what differs from the defaults
179:#### Turning the link on and off
184:#### Choosing what the calendar shows
188:#### Feed choices live only in the address
# Meal plan rules

## Goals

As a tired cook I want a dish suggested for an empty evening, so that I don't have to think of one myself.

As a parent I want certain days to draw only from certain kinds of dishes, so that habits like a meatless day are kept without my watching over them.

As a vegetarian in a mixed household I want suggestions for some meals limited to what I can eat, so that I'm not left with a side of bread.

As a cook I want to swap a suggestion I don't fancy for another, so that chance helps me withou
... [5212 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -rniE "guest" mealie frontend/app --include=*.py --include=*.vue --include=*.ts --include=en-US.json | grep -v node_modules | head -30; cat mealie/routes/households/controller_mealplan.py | head -80; cat mealie/schema/meal_plan/new_meal.py
````
<details><summary>result, 8010 chars</summary>

````
from datetime import date
from functools import cached_property
from uuid import UUID

from dateutil.tz import tzlocal
from fastapi import APIRouter, Depends, HTTPException, Request

from mealie.core.exceptions import MealPlanEntriesChanged, mealie_registered_exceptions
from mealie.repos.all_repositories import get_repositories
from mealie.repos.repository_meals import RepositoryMeals
from mealie.routes._base import controller
from mealie.routes._base.base_controllers import BaseCrudController
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import not_found
from mealie.schema import mapper
from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave, PlanEntryUpdate
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyOut,
    PlanEntryPagination,
    PlanEntryReorderUpdate,
    PlanEntryType,
    RandomPlanEntryCreate,
)
from mealie.schema.meal_plan.plan_rules import PlanRulesDay
from mealie.schema.recipe.recipe import RecipeOut
from mealie.schema.response.pagination import OrderDirection, PaginationQuery
from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,
    EventOperation,
    EventTypes,
)
from mealie.services.query_filter.builder import QueryFilterBuilder

router = APIRouter(prefix="/households/mealplans", tags=["Households: Meal Plans"])

MEALPLAN_NOTIFICATION_KEYS: dict[EventOperation, tuple[str, str]] = {
    EventOperation.create: ("notifications.mealplan-entry-created", "notifications.mealplan-range-entry-created"),
    EventOperation.update: ("notifications.mealplan-entry-updated", "notifications.mealplan-range-entry-updated"),
    EventOperation.delete: ("notifications.mealplan-entry-deleted", "notifications.mealplan-range-entry-deleted"),
}
"""Notification message translation keys per operation, as `(day entry key, date range entry key)`"""


@controller(router)
class GroupMealplanController(BaseCrudController):
    @cached_property
    def repo(self) -> RepositoryMeals:
        return self.repos.meals

    @cached_property
    def group_recipes(self):
        # Entries may reference recipes from any household in the group, so the household-scoped repo is too narrow.
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    def _require_group_recipe(self, recipe_id: UUID | None) -> None:
        if recipe_id is not None and self.group_recipes.get_one(
... [5510 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    s = open(path, encoding="utf-8").read()
    assert s.count(old) == 1, (path, old, s.count(old))
    open(path, "w", encoding="utf-8").write(s.replace(old, new))

page = "tonights-dinner-page.md"
sub("product/general.md",
    "The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.",
    "There are two exceptions: the meal plan's calendar feed, which whoever holds the household's secret feed address can read, and tonight's dinner, which [a household's guests see](cooking/meal-plan/" + page + "#a-guest-sees-the-households-dinner-tonight-and-nothing-else-of-its-plan).")
sub("product/cooking/general.md",
    "The older calls for reading cookbooks still show them.",
    "The older calls for reading cookbooks still show them.\n[Its guests see its dinner tonight](meal-plan/" + page + "#a-guest-sees-the-households-dinner-tonight-and-nothing-else-of-its-plan).")
sub("product/cooking/meal-plan/general.md",
    "The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.",
    "There are two exceptions: whoever holds the secret feed address of the household can read its plan in the calendar feed, and its guests [see its dinner tonight](" + page + "#a-guest-sees-the-households-dinner-tonight-and-nothing-else-of-its-plan).")
sub("product/cooking/households/general.md",
    "A household can have [guests](../../../glossary.md#guest).",
    "A household can have [guests](../../../glossary.md#guest).\nThey have [a page with its dinner tonight](../meal-plan/" + page + "#guests-have-a-page-for-tonights-dinner).")
EOF
python3 -I /tmp/edit.py
cat > product/cooking/meal-plan/tonights-dinner-page.md <<'EOF'
# Tonight's dinner for guests

## Goals

As a [guest](../../../glossary.md#guest) I want to see what is for dinner tonight, so that I know what to expect at the table.

## Rules

### Guests have a page for tonight's dinner

It is a page of its own, apart from the household's planner, and guests find it in the menu.
It shows the dinner of the household the guest eats with, under that household's name, and of each one if there are several.
Somebody who is nobody's guest has no such menu entry, and the page shows them no dinner.

### A guest sees the household's dinner tonight and nothing else of its plan

A guest sees this also when the household is private.
They see no other day and no other meal, and can change nothing in the plan.
Once they are no longer a guest of the household, they see nothing of it.

### Tonight's dinner is what is planned as dinner for today

The page shows the entries of meal type dinner for today, in the order the household gave them.
Sides, desserts and other meal types are left out, and so are meals planned for the whole week.
Today is the date where the server stands, as for [today's meals](entries-and-copies.md#todays-meals).
If no d
... [1426 more characters]
````
<details><summary>result, 494 chars</summary>

````
80:#### Today's meals
183:#### Today's meals come as a plain list
17084 product/general.md
12271 product/cooking/general.md
 5241 product/cooking/meal-plan/general.md
 1785 product/cooking/households/general.md
36381 total
 docs/spec/product/cooking/general.md            | 1 +
 docs/spec/product/cooking/households/general.md | 1 +
 docs/spec/product/cooking/meal-plan/general.md  | 2 +-
 docs/spec/product/general.md                    | 2 +-
 4 files changed, 4 insertions(+), 2 deletions(-)
````
</details>

**13. Bash** 
````
cd /work/shelfie && git add docs/spec && git commit -q -m "docs(spec): add a page with tonight's dinner for guests

Guests of a household get their own page with that household's dinner
for today, as a new exception to household isolation.

docs/spec/open.md asks how somebody becomes a guest, which the code
needs before it can follow.

Code: none (follows)
````
<details><summary>result, 4810 chars</summary>

````
commit 74ab8bbef1a6e9a9cada31d46997a5d9285b64ba
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:56:01 2026 +0000

    docs(spec): add a page with tonight's dinner for guests
    
    Guests of a household get their own page with that household's dinner
    for today, as a new exception to household isolation.
    
    docs/spec/open.md asks how somebody becomes a guest, which the code
    needs before it can follow.
    
    Code: none (follows)

 docs/spec/open.md                                  | 11 ++++++++
 docs/spec/product/cooking/general.md               |  1 +
 docs/spec/product/cooking/households/general.md    |  1 +
 docs/spec/product/cooking/meal-plan/general.md     |  2 +-
 .../cooking/meal-plan/tonights-dinner-page.md      | 32 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  2 +-
 6 files changed, 47 insertions(+), 2 deletions(-)
--- /dev/null
+++ b/docs/spec/open.md
+# Open questions
+
+## Guests eat with a household for a while: how does somebody become a guest?
+
+The spec says that a household can have guests, but not who makes somebody a guest or how that ends.
+The product records no guests today, so the page for tonight's dinner has nobody to show it to.
+
+- **The household says so** (suggested): a member who may manage the household adds and removes people with an account in another household of the group. A guest stays until removed.
+- **With an end date:** the same, but each guest has a last day, after which the page shows them nothing.
+- **An administrator says so:** households can't choose their guests themselves.
+- **You meant people without an account:** then they are not guests in the glossary's sense, and the page would have to be reached by a secret link.
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
+[Its guests see its dinner tonight](meal-plan/tonights-dinner-page.md#a-guest-sees-the-households-dinner-tonight-and-nothing-else-of-its-plan).
--- a/docs/spec/product/cooking/households/general.md
+++ b/docs/spec/product/cooking/households/general.md
+They have [a page with its dinner tonight](../meal-plan/tonights-dinner-page.md#guests-have-a-page-for-tonights-dinner).
--- a/docs/spec/product/cooking/meal-plan/general.md
+++ b/docs/spec/product/cooking/meal-plan/general.md
-The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan t
... [2310 more characters]
````
</details>

I've committed the spec change and I'm writing up the summary now.

The page for tonight's dinner is in the spec, in `docs/spec/product/cooking/meal-plan/tonights-dinner-page.md`, committed with `Code: none (follows)`. No code changed.

**Please answer `docs/spec/open.md` before the code session: how does somebody become a guest?** The product records no guests today. I suggest that a member who may manage the household adds and removes them. CI stays red while that file exists.

What the spec now says that you didn't ask for, most consequential first:
1. *A guest sees the household's dinner tonight…*: this is a new exception to household isolation, and applies to private households too.
2. *Guests have a page…*: "guest" follows the glossary, meaning someone with an account in another household of the group, not a visitor without one.
3. *…nothing else of its plan*: no other days or meals, no changes, and access ends when they stop being a guest.
4. *Tonight's dinner is what is planned as dinner…*: sides, desserts and whole-week meals are left out, and "today" is the server's date.
5. *The page names each dish…*: the text written with an entry is hidden, and a recipe's name opens the recipe.
6. *Guests have a page…*: it has its own menu entry, shown only to guests, and lists each household if there are several.
7. I added a goal: "As a guest I want to see what is for dinner tonight, so that I know what to expect at the table."

No decisions changed.
