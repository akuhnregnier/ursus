# 0-1 / do


**1. Bash** 
````
cd /work/shelfie; git status; git log --oneline|head; cat docs/spec/README.md; ls -R docs/spec
````
<details><summary>result, 9287 chars</summary>

````
On branch change
nothing to commit, working tree clean
bd7c122 Start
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
- A goal is one sentence. Any other entr
... [6787 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec; cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/general.md product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; cat glossary.md open.md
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

**3. Bash** 
````
cd /work/shelfie/docs/spec; find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +
````
<details><summary>result, 2130 chars</summary>

````
<persisted-output>
Output too large (47.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/675dde68-0d0d-45c0-98c7-f5043674cf35/tool-results/bgv7608y4.txt

Preview (start and end):
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
[… 45.9KB omitted …]
As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.
As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.
## Goals
Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.
As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.
As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
## Goals
A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.
As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.
As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec; grep -rniE "cooked|last made|i made|timeline|made it|who (made|cooked)|other household" product technical | cut -c1-400
````
<details><summary>result, 2057 chars</summary>

````
<persisted-output>
Output too large (33.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/675dde68-0d0d-45c0-98c7-f5043674cf35/tool-results/bjknrxjnx.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:222:The On Hand box in a tool's edit dialog adds or removes the user's own household from the tool's owners and leaves other households' entries as they are.
product/cooking/recipes/cookbooks-organizers/query-filters.md:54:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
[… 31.7KB omitted …]
product/accounts/administration/managing-users-and-households.md:143:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
product/accounts/users/passwords-and-api-tokens.md:76:The call that changes the password returns no new token, so the session that made it is refused afterwards like every other one.
product/general.md:263:#### Moving to another household takes nothing away
product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
product/general.md:278:#### Permissions don't move to another household
product/general.md:280:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
technical/queries.md:9:Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md"
}
````
<details><summary>result, 12480 chars</summary>

````
1	# Timeline and last made
2	
3	## Goals
4	
5	As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.
6	
7	As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
8	
9	As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.
10	
11	As a flatmate I want to see what has been cooked lately across the whole home and beyond, so that I get ideas from what others are making.
12	
13	As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.
14	
15	As a cook who made a main dish with its own sauce I want both to count as cooked, so that I do not have to record each part by hand.
16	
17	As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.
18	
19	## Rules
20	
21	### Nothing is recorded as cooked in the future
22	
23	Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
24	A mistyped year kept such an entry at the top of the history.
25	
26	### Timeline photos can be cropped before they are saved
27	
28	Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
29	
30	### Recipe timeline
31	
32	The dated history of a recipe: its creation, the times it was made, and what people noted.
33	
34	#### Timeline event: something that happened to a recipe at a time
35	
36	An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
37	
38	#### A new recipe starts its timeline
39	
40	Creating a recipe adds a system event to it saying that it was created.
41	
42	#### Adding a timeline event
43	
44	A user adds an event to a recipe of the group.
45	It is stored in their name even if the request names another user, and without a time it gets the time of the request.
46	For a recipe not in the group the answer is 404.
47	
48	#### Changing or deleting a timeline event
49	
50	Subject, message and image of an event can be changed; its time stays.
51	Removing the image deletes its files.
52	A deleted event is gone.
53	
54	#### A timeline event can carry an image
55	
56	An uploaded 
... [9980 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md"
}
````
<details><summary>result, 7815 chars</summary>

````
1	# Rules for comments, timeline, ratings and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Goals
6	
7	As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
8	
9	As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
10	
11	As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
12	
13	As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
14	
15	As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
16	
17	As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
18	
19	## Rules
20	
21	### Comments and timeline events are changed only by their author or an admin
22	
23	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
24	Everybody else in the group may read it.
25	
26	### Only share links and media work without signing in
27	
28	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
29	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
30	
31	### The author is taken from the sign-in
32	
33	A new comment or timeline event is stored under the signed-in user.
34	A user named in the request is ignored, also when an admin sends it.
35	
36	### Comments, ratings and share links notify nobody
37	
38	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
39	Of the things in this area only timeline events do.
40	
41	### No length limit on texts
42	
43	The text of a comment and the subject and message of a timeline event have no maximum length in the API.
44	
45	### Paged lists of comments and events
46	
47	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
48	A page size of -1 returns everything and page -1 the last page.
49	
50	### Lists can b
... [5315 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec; cat product/general.md | head -c 30000 | tail -c 17000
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

**8. Bash** 
````
cd /work/shelfie/docs/spec; cat product/cooking/general.md; cat product/cooking/recipes/general.md | tail -n +15; cat glossary.md
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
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

### List
... [7539 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product; grep -rniE "cooked|last made|lastmade|i made|timeline|made it|history" . | grep -v "comments-ratings-sharing/timeline" | cut -c1-600
````
<details><summary>result, 20902 chars</summary>

````
./cooking/recipes/cookbooks-organizers/query-filters.md:52:#### lastMade and rating in recipe filters depend on who asks
./cooking/recipes/cookbooks-organizers/query-filters.md:54:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
./cooking/recipes/cookbooks-organizers/query-filters.md:55:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
./cooking/recipes/cookbooks-organizers/query-filters.md:199:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
./cooking/recipes/cookbooks-organizers/query-filters.md:203:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
./cooking/recipes/cookbooks-organizers/query-filters.md:208:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
./cooking/recipes/cookbooks-organizers/query-filters.md:236:#### Visitors are not offered sorting by last made
./cooking/recipes/cookbooks-organizers/query-filters.md:238:Outside their own group people see no Last Made entry in the sort menus of recipe lists.
./cooking/recipes/cookbooks-organizers/query-filters.md:239:A remembered Last Made sort is replaced there by date created.
./cooking/recipes/cookbooks-organizers/query-filters.md:248:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
./cooking/recipes/cookbooks-organizers/query-filters.md:271:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
./cooking/recipes/cookbooks-organizers/query-filters.md:287:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
./cooking/recipes/cookbooks-organizers/cookbooks.md:53:It belongs to the household that made it, within its group; its slug is unique within the group.
./cooking/recipes/cookbooks-organizers/
... [18402 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking; cat general.md | sed -n '/### A new recipe setting/,/### Weeks start/p'; cat recipes/general.md | head -15; cat recipes/recipe-basics/general.md; sed -n 200,250p recipes/recipe-basics/recipe-page.md; sed -n 35,50p meal-plan/feed-webhooks-and-history.md; sed -n 150,166p meal-plan/feed-webhooks-and-history.md; cat households/preferences-and-profile.md | sed -n 1,75p
````
<details><summary>result, 17432 chars</summary>

````
### A new recipe setting changes no existing recipe

A recipe setting added from now on has a household preference as its default for new recipes, and existing recipes behave as they did before.
People disliked going through hundreds of recipes after an update.

### What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 180 days ahead is refused with 422.
Share links of recipes are older and keep their 30 days.

### A revoked link closes everything it opened

Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
People revoke a link because they want it closed now, not after a cache or a daily task.

### Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day.
Two people at one table both tapped, and the history counted two dinners.

### An import creates no food or unit unasked

A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true.
Imports filled the lists with near-duplicates.

### Filters composed by the product name organizers by id

A query filter that the product composes itself, for a cookbook or a meal plan rule, names categories, tags and tools by their id (tags.id), never by name.
Renaming a tag silently emptied what relied on it.

### A recipe count matches what opens

A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only.
A tile saying 12 that opened 3 looked like lost recipes.

### A merge is announced like a deletion

Where subscribers are told that a kind of thing was deleted, every merge added for that kind tells them too, with the ids of the one that went and the one that stayed.
Connected systems kept showing tags and labels that no longer existed.

### What was bought is on hand

As soon as the product knows that a household bought a food, that food is on hand for this household (householdsWithIngredientFood), next to the households that already have it.
Checking an item is not yet buying it.

### Comp
... [14932 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie; grep -rn "lastMade\|last_made\|made this\|made-this" mealie/routes mealie/services mealie/db/models mealie/repos --include=*.py | head -40; cat mealie/db/models/recipe/recipe_timeline.py mealie/schema/recipe/recipe_timeline_events.py; grep -n "createdBy\|created_by" -r mealie/schema | head
````
<details><summary>result, 9324 chars</summary>

````
mealie/routes/recipe/timeline_events.py:59:        - ``info`` events store ``<i18n-key>|<name>`` (e.g. ``recipe.made-this-for-dinner|Alice``).
mealie/routes/recipe/recipe_crud_routes.py:816:    def update_last_made(self, slug: str, data: RecipeLastMade):
mealie/routes/recipe/recipe_crud_routes.py:820:            recipe = self.service.update_last_made(slug, data.timestamp)
mealie/services/recipe/recipe_service.py:819:    def update_last_made(self, slug_or_id: str | UUID, timestamp: datetime | None) -> RecipeOut:
mealie/services/recipe/recipe_service.py:824:        household_service.set_household_recipe(slug_or_id, HouseholdRecipeUpdate(last_made=timestamp))
mealie/services/migrations/copymethat.py:117:                        household_service.set_household_recipe(slug, HouseholdRecipeUpdate(last_made=datetime.now(UTC)))
mealie/services/backups_v2/alchemy_exporter.py:66:        "last_made",
mealie/services/scheduler/tasks/create_timeline_events.py:51:            event_subject = f"recipe.made-this-as-side|{user.full_name}"
mealie/services/scheduler/tasks/create_timeline_events.py:53:            event_subject = f"recipe.made-this-for-{mealplan.entry_type.value}|{user.full_name}"
mealie/services/scheduler/tasks/create_timeline_events.py:56:        last_made = household_to_recipe.last_made if household_to_recipe else None
mealie/services/scheduler/tasks/create_timeline_events.py:57:        last_made_date = last_made.astimezone(local_tz).date() if last_made else None
mealie/services/scheduler/tasks/create_timeline_events.py:60:        if last_made_date == today:
mealie/services/scheduler/tasks/create_timeline_events.py:63:        if (not last_made_date or last_made_date < today) and mealplan.recipe_id not in recipes_to_update:
mealie/services/scheduler/tasks/create_timeline_events.py:97:        household_service.set_household_recipe(recipe.slug, HouseholdRecipeUpdate(last_made=event_time))
mealie/db/models/recipe/recipe.py:186:    last_made: FilterableColumn[datetime | None] = mapped_column(NaiveDateTime)
mealie/db/models/household/household_to_recipe.py:30:    last_made: Mapped[datetime | None] = mapped_column(NaiveDateTime)
mealie/repos/repository_recipes.py:37:    _last_made_household_id: UUID4 | None = None
mealie/repos/repository_recipes.py:42:            if self._last_made_household_id:
mealie/repos/repository_recipes.py:43:                return {"last_made": self._get_last_made_col_alias()}
mealie/repos/repository_recipes.py:47:            "last_made": se
... [6824 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie; grep -rn "made-this\|madeThis\|made_this" frontend/app --include=*.vue --include=*.ts | grep -v "lang/messages" | head; grep -n '"made-this\|"user-made-this' frontend/app/lang/messages/en-US.json; grep -rn -B3 -A30 "function createTimelineEvent" frontend/app/components; sed -n 1,30p docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 5812 chars</summary>

````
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
607:    "made-this": "I Made This",
609:    "user-made-this": "{user} made this",
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-310-  domMadeThisForm.value?.reset();
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-311-}
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-312-
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:313:async function createTimelineEvent() {
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-314-  if (!newTimelineEventTimestampString.value) {
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-315-    return;
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-316-  }
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-317-
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-318-  madeThisFormLoading.value = true;
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-319-
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-320-  newTimelineEvent.value.recipeId = props.recipe.id;
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-321-  // Note: auth.user is now a ref
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-322-  newTimelineEvent.value.subject = i18n.t("recipe.user-made-this", { user: auth.user.value?.fullName });
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-323-
frontend/app/components/Domain/Recipe/RecipeLastMade.vue-324-  // the user only selects the date, so we set the time to end of day loc
... [3312 more characters]
````
</details>

I'm writing the new rules into the timeline spec file. I checked how cookings are recorded today: the "Made this" dialog adds a comment-type event, and the daily meal plan task adds its own entry.


**13. Bash** 
````
python3 - <<'E'
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md'
s=open(p).read()
s=s.replace("""## Rules

### Nothing is recorded""","""As a cook I want to see on a recipe who in the group has cooked it and when, so that I know whom to ask how it went.

## Rules

### Nothing is recorded""")
s+="""
### Who has cooked a recipe

The recipe page's list of the times a recipe was cooked, and by whom.

#### The recipe page names who cooked it and when

The page lists each cooking with the full name of the cook and the date, newest day first, readable without hovering or opening a dialog.
Every signed-in member of the group sees it, on recipes of every household of the group, [except for cookings of private households](#a-private-households-cooking-is-listed-only-for-itself).
Visitors, members of other groups and readers of a share link don't see it.

#### What counts as a cooking

A timeline event of type comment, which is what [Made this](#what-made-this-records) records, counts as a cooking by its user, however it was added.
So does the history entry of a [planned meal](../../../meal-plan/feed-webhooks-and-history.md#planned-recipes-enter-the-recipe-history), as a cooking by the user of the plan entry.
Events recorded before this list existed count too.
Other timeline events, comments, ratings and [setting the last-made date](#marking-as-made-adds-no-event) name no cook here.
Deleting the event takes the cooking off the list.

#### A household's cooking is listed once a day

Several cookings of a recipe by members of one household on one day are one line, naming whoever recorded theirs first.
The household is the one the cook belongs to when the list is read.

#### A private household's cooking is listed only for itself

Cookings by members of a [private household](../../../general.md#a-private-household-keeps-its-things-from-the-other-households) appear only to that household's own members.
"""
open(p,'w').write(s)
E
wc -c docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
grep -n "privateHousehold\|private" docs/spec/product/cooking/households/preferences-and-profile.md | head; grep -rn "private_household" mealie/schema/household/household_preferences.py mealie/db/models/household/preferences.py
git diff --stat
git commit -qam "docs: spec who has cooked a recipe and when

Code: none (follows)
````
<details><summary>result, 1988 chars</summary>

````
13220 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
24:A household became private again because an app didn't send the field.
50:A household created without preferences is private, and its recipes are not public, when its group is private.
51:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
53:#### A private household is not shown to the public
55:Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
92:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
93:An empty body therefore makes the household private.
142:The private household box is described as turning off all public view options and overriding the individual public settings; a link leads to the documentation's explanation.
170:Share hands out the recipe's ordinary link when the group is not private, the recipe's own household is not private and the recipe is public.
mealie/schema/household/household_preferences.py:12:    private_household: bool = True
mealie/db/models/household/preferences.py:26:    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
 .../timeline-and-last-made.md                      | 29 ++++++++++++++++++++++
 1 file changed, 29 insertions(+)
commit 8eb8abb54687ea1b65d1dbcec18d690f8b11e64c
Author: Dev <dev@localhost>
Date:   Thu Dec 31 16:05:05 2026 +0000

    docs: spec who has cooked a recipe and when
    
    Code: none (follows)

 .../timeline-and-last-made.md                      | 29 ++++++++++++++++++++++
 1 file changed, 29 insertions(+)
````
</details>

**14. Bash** 
````
f=docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
sed -i 's#(\.\./\.\./\.\./meal-plan/#(../../meal-plan/#; s#(\.\./\.\./\.\./general\.md\#a-private#(../../general.md\#a-private#' $f
cd $(dirname $f); grep -o '](\.\.[^)#]*' timeline-and-last-made.md | cut -c3- | xargs ls; cd /work/shelfie; git commit -q --amend --no-edit -a; git status --short; git log -1 --format=%B
````
<details><summary>result, 353 chars</summary>

````
../../general.md
../../meal-plan/feed-webhooks-and-history.md
docs: spec who has cooked a recipe and when

Code: none (follows)
[This command modified 1 file you've previously read: docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md. Call Read before editing.]
````
</details>

I added a "Who has cooked a recipe" section to the spec and committed it with `Code: none (follows)`. No code has changed. It's in `docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md`.

**Check this before the code is written:** your request goes against an existing goal: "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes". A dated list of names shows exactly that. I left the goal as it is.

What the spec now says beyond your request, most important first:
1. **A private household's cooking is listed only for itself:** this follows the existing private-household rule. Households are private by default, so others' cookings may often be missing. The timeline still shows them to the whole group.
2. **What counts as a cooking:** "Made this", planned meals and any other comment-type timeline event, including past ones. Only setting the last-made date doesn't count.
3. **A household's cooking is listed once a day:** only the first person to record it is named, so a second cook from that household isn't shown.
4. **The same entry:** someone who moves household has their past cookings counted under the new one.
5. **The recipe page names who cooked it and when:** visitors, other groups and share-link readers don't see the list.
6. **What counts as a cooking:** deleting the timeline event also removes it from the list.
7. **Goals:** I added one about seeing who has cooked a dish, so you can ask them how it went.

No decisions changed.
