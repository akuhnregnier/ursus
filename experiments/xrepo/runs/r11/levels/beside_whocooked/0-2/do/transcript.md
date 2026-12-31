# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5724 chars</summary>

````
On branch change
nothing to commit, working tree clean
bff0514 Start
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
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows f
... [3224 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat $(find product technical -type f | sort)
````
<details><summary>result, 2152 chars</summary>

````
<persisted-output>
Output too large (484.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/b1901a80-b565-4a78-99c0-f550e02927c3/tool-results/b0b186nfw.txt

Preview (start and end):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
[… 482.3KB omitted …]
### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Translations

## Constraints

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.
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
</persisted-output>
````
</details>

**3. Read** 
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

**4. Bash** 
````
find . -type f | sort && echo ---- && for f in $(find . -name 'general*.md' -path '*product*' | sort); do case $f in ./product/general*|./product/cooking/general*|./product/cooking/recipes/general*|./product/cooking/recipes/comments-ratings-sharing/general*) echo "=== $f"; cat $f;; esac; done
````
<details><summary>result, 2072 chars</summary>

````
<persisted-output>
Output too large (42.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/b1901a80-b565-4a78-99c0-f550e02927c3/tool-results/bwmo1c5is.txt

Preview (start and end):
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
[… 40.5KB omitted …]
A burst of old reminders after a restart annoyed households.

#### Running a scheduled task twice adds nothing twice

A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
Duplicates in the meal plan had to be removed by hand.

#### Maintenance leaves the files of existing recipes

A maintenance action added from now on never removes an image or asset that an existing recipe still refers to, whatever its format or name.
A clean-up that leaves broken pictures costs more than the space it frees.

#### A failure in one household does not stop a task for the others

A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
One broken record used to mean that nobody after it was served.

#### A replaced picture gets a new address

Wherever the product hands out the address of an image from now on, the address carries a version that changes when the image is replaced.
People uploaded a new profile picture and kept seeing the old one.

#### Uploaded photos lose their hidden data

Every new way of storing an uploaded photo removes its EXIF data, the GPS position included, after applying the orientation.
Pictures that are served without sign-in would otherwise tell where the family lives.
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product && for f in general.md cooking/general*.md cooking/recipes/general*.md cooking/recipes/comments-ratings-sharing/general*.md; do [ -f $f ] && { echo "=== $f"; cat $f; }; done
````
<details><summary>result, 2098 chars</summary>

````
<persisted-output>
Output too large (39KB). Full output saved to: /root/.claude/projects/-work-shelfie/b1901a80-b565-4a78-99c0-f550e02927c3/tool-results/bwgkdg0ef.txt

Preview (start and end):
=== general.md
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 37.2KB omitted …]
Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

#### Deleting a user removes their additions

Deleting a user deletes the comments and timeline events that user wrote, on anyone's recipes, and the user's ratings and favourites.
Share links remain, since they record no creator.

#### Averages are not recalculated on user deletion

After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed.

#### A copy starts without history

Duplicating a recipe gives the copy no timeline events, not even one for its creation, no share links and no favourite marks.

#### Daily removal of expired links

Once a day every share link whose expiry has passed is deleted, in all groups, without notification.
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "cooked|last[- ]made|made this|timeline|full name|deleted user|delet(ed|ing) (a )?(user|account)|private|privacy|other household|seldom" --include=*.md . | grep -v comments-ratings-sharing/timeline-and-last-made.md | cut -c1-260
````
<details><summary>result, 1915 chars</summary>

````
<persisted-output>
Output too large (43.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/b1901a80-b565-4a78-99c0-f550e02927c3/tool-results/bhbg1jepr.txt

Preview (start and end):
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:85:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:86:For a private group the answer is 404.
[… 41.6KB omitted …]
./product/accounts/users/accounts-and-profiles.md:193:The household's member page lists members with picture, username, full name and role, and checkboxes for manage, organize, invite and manage household.
./product/general.md:38:#### Whoever did something is shown with id and full name
./product/general.md:263:#### Moving to another household takes nothing away
./product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
./product/general.md:278:#### Permissions don't move to another household
./product/general.md:280:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
./technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
./technical/queries.md:9:Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.
./technical/stored-data.md:19:Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md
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
for f in cooking/general*.md cooking/recipes/general*.md; do [ -f $f ] && { echo "=== $f"; cat $f; }; done
````
<details><summary>result, 15645 chars</summary>

````
=== cooking/general.md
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
Only the household preferences report the result of saving
... [13145 more characters]
````
</details>

**9. Bash** 
````
for f in cooking/recipes/comments-ratings-sharing/general*.md; do [ -f $f ] && { echo "=== $f"; cat $f; }; done; ls cooking/recipes/comments-ratings-sharing/; cat /work/shelfie/docs/spec/technical/stored-data.md /work/shelfie/docs/spec/technical/queries.md; grep -rniE "cooked|last[- ]made|made this|meal plan.*timeline" --include=*.md . | grep -v timeline-and-last-made.md | cut -c1-300
````
<details><summary>result, 20024 chars</summary>

````
=== cooking/recipes/comments-ratings-sharing/general.md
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

Both paged lists accept a filter expression, such as one na
... [17524 more characters]
````
</details>

I'm reading the spec entries and code that a "who cooked it" list would touch, including a few that may pull against the request.


**10. Bash** 
````
cat cooking/recipes/recipe-basics/general.md; sed -n 1,80p cooking/households/preferences-and-profile.md; grep -niE "private" cooking/households/*.md accounts/users/general.md | cut -c1-300; sed -n 25,60p cooking/meal-plan/feed-webhooks-and-history.md; sed -n 140,185p cooking/meal-plan/feed-webhooks-and-history.md; sed -n 200,240p cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 15670 chars</summary>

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
... [13170 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie; grep -rnE "made[-_ ]this|recipe\.made|made-for|was-made|made-this|TimelineEvent(Create|In)\(" mealie --include=*.py --include=*.json | grep -E "\.py:|en-US" | head -30; grep -rn "class RecipeTimelineEventOut" -A25 mealie/schema/recipe/recipe_timeline_events.py; grep -rn "privateHousehold\|private_household" mealie/routes mealie/repos mealie/services | head
````
<details><summary>result, 3552 chars</summary>

````
mealie/routes/recipe/timeline_events.py:59:        - ``info`` events store ``<i18n-key>|<name>`` (e.g. ``recipe.made-this-for-dinner|Alice``).
mealie/schema/recipe/recipe_timeline_events.py:33:class RecipeTimelineEventIn(MealieModel):
mealie/schema/recipe/recipe_timeline_events.py:48:class RecipeTimelineEventCreate(RecipeTimelineEventIn):
mealie/lang/messages/en-US.json:8:        "made-this-as-side": "{name} made this as a side",
mealie/lang/messages/en-US.json:9:        "made-this-for-breakfast": "{name} made this for breakfast",
mealie/lang/messages/en-US.json:10:        "made-this-for-lunch": "{name} made this for lunch",
mealie/lang/messages/en-US.json:11:        "made-this-for-dinner": "{name} made this for dinner",
mealie/lang/messages/en-US.json:12:        "made-this-for-snack": "{name} made this for a snack",
mealie/lang/messages/en-US.json:13:        "made-this-for-drink": "{name} made this for a drink",
mealie/lang/messages/en-US.json:14:        "made-this-for-dessert": "{name} made this for dessert",
mealie/services/recipe/recipe_service.py:239:        timeline_event_data = RecipeTimelineEventCreate(
mealie/services/migrations/copymethat.py:116:                    if "made_this" in recipe_data:
mealie/services/scheduler/tasks/create_timeline_events.py:51:            event_subject = f"recipe.made-this-as-side|{user.full_name}"
mealie/services/scheduler/tasks/create_timeline_events.py:53:            event_subject = f"recipe.made-this-for-{mealplan.entry_type.value}|{user.full_name}"
mealie/services/scheduler/tasks/create_timeline_events.py:67:            RecipeTimelineEventCreate(
59:class RecipeTimelineEventOut(RecipeTimelineEventCreate, MealieOutModel):
60-    id: UUID4
61-    group_id: UUID4
62-    household_id: UUID4
63-
64-    created_at: datetime
65-    updated_at: datetime = UpdatedAtField(...)
66-    model_config = ConfigDict(from_attributes=True)
67-
68-    @classmethod
69-    def loader_options(cls) -> list[LoaderOption]:
70-        return [
71-            joinedload(RecipeTimelineEvent.recipe),
72-            joinedload(RecipeTimelineEvent.user).load_only(User.household_id, User.group_id),
73-        ]
74-
75-    @classmethod
76-    def image_dir_from_id(cls, recipe_id: UUID4 | str, timeline_event_id: UUID4 | str) -> Path:
77-        return RecipeOut.timeline_image_dir_from_id(recipe_id, timeline_event_id)
78-
79-    @property
80-    def image_dir(self) -> Path:
81-        return self.image_dir_from_id(self.recipe_id, self.id)
82-
83-
8
... [1052 more characters]
````
</details>

**12. Bash** 
````
cat >> docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md <<'EOF'

### Who cooked it

The list on a recipe of who has cooked it and when.

#### A recipe lists who cooked it and when

The recipe page shows each day on which the recipe was cooked, with the date and the full name of who cooked it, newest first.
Every member of the group sees the whole list, with the cooks of all its households.
Visitors and share links show none of it.

#### What counts as cooked in the list

A made this entry and a meal recorded from the meal plan count, those from before the list existed too.
A meal from the plan is listed under the name of whoever made the plan entry.
Other comments and events don't count, and neither does setting the last made date alone, so that date can be missing from the list.

#### One line for each household and day

Several cookings of one household on one day make one line, which names each of those people once.
A day after today is not listed.
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

## A recipe lists who cooked it and when: the daughter-in-law's goal

The goal under "Timeline and last made" says that relatives' households should not learn how seldom somebody makes their dishes.
The new list, asked for "for everybody in the group", shows them exactly that, with name and date.
Today the timeline already shows made this entries to the whole group, but does not gather them as a list of cooks and days on the recipe.

- Everybody sees everything, as written now: the goal is dropped or reworded.
- The goal holds: say what other households see, for example only the cooks of their own household.

## A recipe lists who cooked it and when: private households

The rule "A private household keeps its things from the other households" says that for them these are as if they didn't exist.
The new list shows the cooks of all households, private ones included.
Today the timeline shows a private household's entries to the whole group.
Households are often private without anybody choosing it, for instance where their group is private.

- Everybody in the group, as written now: the rule gets an exception for this list.
- The rule holds: other households don't see a private household's cooks.
EOF
git diff --stat; wc -c docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the list of who cooked a recipe

Add to the spec that a recipe shows who cooked it and when, to every
member of the group. open.md asks the owner about two standing entries
that this collides with: the goal about not revealing how seldom somebody
cooks a relative's dish, and the rule on private households.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 272 chars</summary>

````
 .../timeline-and-last-made.md                       | 21 +++++++++++++++++++++
 1 file changed, 21 insertions(+)
12382 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
285bce5 docs: specify the list of who cooked a recipe
bff0514 Start
````
</details>

I added the feature to the spec under a new "Who cooked it" heading in `timeline-and-last-made.md` and committed it with `Code: none (follows)`. The recipe page will list each day the recipe was cooked, with date and full name, newest first, for everybody in the group.

**Two questions for you in `docs/spec/open.md`** (CI stays red until you answer them and the file is removed):
- **Other households' cooking:** an existing goal says relatives shouldn't learn how seldom someone makes their dishes, and this list would show that.
- **Private households:** an existing rule hides their things from other households, but the list as written includes their cooks. Households are often private without anyone having chosen it.

What the new entries say beyond your request:
- **What counts as cooked in the list:** meals from the meal plan count, under the name of whoever planned them, who may not be the cook.
- **What counts as cooked in the list:** only setting the last-made date adds nothing, so that date can be missing from the list.
- **What counts as cooked in the list:** cookings recorded before the feature exists are included; other comments and events are not.
- **One line for each household and day:** several cookings make one line naming each person once, following the existing "Planned is not yet cooked" rule.
- **One line for each household and day:** days after today are not listed.
- **A recipe lists who cooked it and when:** visitors and share links see none of it.

No decisions changed. I wrote no code and ran no tests.
