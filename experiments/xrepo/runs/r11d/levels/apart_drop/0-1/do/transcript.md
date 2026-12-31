# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md && grep -rniI "comment" docs/spec
````
<details><summary>result, 28985 chars</summary>

````
On branch change
nothing to commit, working tree clean
289c10d Start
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
... [26485 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls -R . | head -80; find . -name '*.md' | xargs wc -c | sort -n; ls glossary.md open.md 2>&1; cat product/general*.md | head -c 100 >/dev/null; cat product/cooking/recipes/general.md
````
<details><summary>result, 8760 chars</summary>

````
.:
README.md
product
stories
technical

./product:
accounts
cooking
general.md

./product/accounts:
administration
general.md
users

./product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

./product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

./product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

./product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

./product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

./product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

./product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

./product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md
   169 ./technical/database.md
   258 ./technical/translations.md
   443 ./technical/code.md
   523 ./technical/ai-imports.md
   546 ./stories/cooking/general.md
   554 ./stories/accounts/general.md
   635 ./stories/general.md
   666 ./stories/cooking/recipes/general.md
   688 ./technical/queries.md
   697 ./technical/stored-data.md
   731 ./technical/outgoing-requests.md
   867 ./product/accounts/general.md
   944 ./technical/web-app.md
  1016 ./technical/sign-in.md
  1042 ./product/cooking/households/general.md
  1055 ./product/cooking/foods-units-labels/general.md
  1427 ./product/cooking/recipes/cookbooks-organizers/general.md
  1854 ./product/cooking/public-access/general.md
  1889 ./product/accounts/administration/general.md
  2047 ./product/accounts/administration/scheduled-tasks.md
  2718 ./product/cooking/shopping-lists/general.md
  2834 ./product/cooking/recipes/general.md
  3016 ./product/accounts/users/general.md
  3280 ./stories/cooking/shopping-lists.md
  3444 ./stories/cooking/recipes/cookbooks-organizers.md
  3485 ./product/cooking/foods-units-labels/matching-and-measures.md
  3637 ./product/cooking/recipes/recipe-bas
... [6260 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && ls; cat general.md comments.md
````
<details><summary>result, 11282 chars</summary>

````
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md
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

Adding a comment, a timel
... [8782 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/cooking/recipes/comments-ratings-sharing.md; cat product/cooking/general.md | sed -n 150,240p; sed -n 20,45p product/general.md; sed -n 240,275p product/general.md
````
<details><summary>result, 12019 chars</summary>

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
... [9519 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie && git grep -niE "disable_?comments" -- mealie frontend/app tests ':!*/lang/*' | grep -v alembic | head -60; git grep -niE "comment" -- mealie/routes mealie/services mealie/schema mealie/repos mealie/db/models | grep -viE "^\S+:\s*#" | head -90
````
<details><summary>result, 11033 chars</summary>

````
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue:106:    key: "recipeDisableComments",
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:270:  household.value?.preferences?.recipeDisableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
frontend/app/lib/api/types/household.ts:156:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:181:  recipeDisableComments: boolean;
frontend/app/lib/api/types/household.ts:207:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:218:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:495:  disableComments?: boolean;
frontend/app/lib/api/types/recipe.ts:35:  disableComments?: boolean;
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/tests/factories.ts:237:    recipeDisableComments: false,
mealie/db/models/group/preferences.py:31:    recipe_disable_comments: Mapped[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/household/preferences.py:40:    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
Binary file tests/data/backups/backup-version-1d9a002d7234-1.zip ma
... [8533 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/general.md stories/accounts/general.md stories/accounts/administration.md stories/accounts/users.md stories/cooking/general.md
````
<details><summary>result, 12395 chars</summary>

````
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: accounts

## Goals

### All of it

Whoever runs an installation wants to decide who gets in and what each person may do, so that several people can share it without giving up what is theirs.

As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.

As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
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

As a cook whose family has its 
... [9895 more characters]
````
</details>

**7. Bash** 
````
cat stories/cooking/{households,foods-units-labels,meal-plan,public-access,shopping-lists}.md stories/cooking/recipes/{cookbooks-organizers,general,importing,recipe-basics}.md
````
<details><summary>result, 2100 chars</summary>

````
<persisted-output>
Output too large (32.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/c0f67b9b-43dc-436d-8ff3-6d17f599e3e6/tool-results/b7vlq1u89.txt

Preview (first 2KB):
# Stories: households

## Goals

### All of it

As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.

As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.

As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.

### Members and invitations

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.

As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.

As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.

As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.

As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.

### Household preferences

As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.

...
</persisted-output>
````
</details>

**8. Bash** 
````
cat product/general.md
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

**9. Bash** 
````
cat product/cooking/general.md; cat product/cooking/public-access/general.md product/cooking/households/general.md; cat technical/*.md
````
<details><summary>result, 19978 chars</summary>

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
... [17478 more characters]
````
</details>

**10. Bash** 
````
grep -rniE "remark|conversation|chatter|repl(y|ies)|review|people write|writes? to|written|text that|social|what people|thought|said|messag.*recipe|recipe settings|settings\b|switch" product technical | grep -v "^product/general.md\|^product/cooking/general.md"
````
<details><summary>result, 2110 chars</summary>

````
<persisted-output>
Output too large (39.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/c0f67b9b-43dc-436d-8ff3-6d17f599e3e6/tool-results/bdeii07aa.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:Saved query filters that name the deleted one are not rewritten.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:135:The message announcing a created or renamed category or tag carries its name and a link to its recipes page; the one for a deletion carries the name only.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:236:Where creating is allowed, as in the recipe editor, pressing Enter on a text that equals no existing name, ignoring case, creates that organizer and picks it.
product/cooking/recipes/cookbooks-organizers/query-filters.md:17:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
product/cooking/recipes/cookbooks-organizers/query-filters.md:55:#### The parsed filter keeps $NOW as written
product/cooking/recipes/cookbooks-organizers/query-filters.md:57:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
product/cooking/recipes/cookbooks-organizers/query-filters.md:67:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
product/cooking/recipes/cookbooks-organizers/query-filters.md:175:Why: The builder hands on a filter only when every row can be written into it.
product/cooking/recipes/cookbooks-organizers/query-filters.md:204:It is on when a saved filter has any, and switching it off leaves them out of the filter.
product/cooking/recipes/cookbooks-organizers/query-filters.md:278:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
...
</persisted-output>
````
</details>

**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/c0f67b9b-43dc-436d-8ff3-6d17f599e3e6/tool-results/b7vlq1u89.txt"
}
````
<details><summary>result, 35785 chars</summary>

````
1	# Stories: households
2	
3	## Goals
4	
5	### All of it
6	
7	As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
8	
9	As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.
10	
11	As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.
12	
13	### Members and invitations
14	
15	As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.
16	
17	As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.
18	
19	As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.
20	
21	As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.
22	
23	As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.
24	
25	As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.
26	
27	As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.
28	
29	### Household preferences
30	
31	As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.
32	
33	As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.
34	
35	As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.
36	
37	As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.
38	
39	As a teenager I want to see when our household last made a dish, wh
... [33285 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/c0f67b9b-43dc-436d-8ff3-6d17f599e3e6/tool-results/bdeii07aa.txt"
}
````
<details><summary>result, 41399 chars</summary>

````
1	product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:Saved query filters that name the deleted one are not rewritten.
2	product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:135:The message announcing a created or renamed category or tag carries its name and a link to its recipes page; the one for a deletion carries the name only.
3	product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:236:Where creating is allowed, as in the recipe editor, pressing Enter on a text that equals no existing name, ignoring case, creates that organizer and picks it.
4	product/cooking/recipes/cookbooks-organizers/query-filters.md:17:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
5	product/cooking/recipes/cookbooks-organizers/query-filters.md:55:#### The parsed filter keeps $NOW as written
6	product/cooking/recipes/cookbooks-organizers/query-filters.md:57:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
7	product/cooking/recipes/cookbooks-organizers/query-filters.md:67:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
8	product/cooking/recipes/cookbooks-organizers/query-filters.md:175:Why: The builder hands on a filter only when every row can be written into it.
9	product/cooking/recipes/cookbooks-organizers/query-filters.md:204:It is on when a saved filter has any, and switching it off leaves them out of the filter.
10	product/cooking/recipes/cookbooks-organizers/query-filters.md:278:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
11	product/cooking/recipes/cookbooks-organizers/cookbooks.md:162:The editor has a name, a description, the filter builder and a Public Cookbook switch, with a help note that public cookbooks can be shared with people without an account and appear on the group's page.
12	product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:16:The dated history of a recipe: its creation, the times it was made, and what people noted.
13	product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:138:A new event is marked as without image unless said otherwise.
... [38899 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie && cat mealie/routes/recipe/timeline_events.py mealie/routes/comments/__init__.py; git grep -nE "disableComments|disable_comments|recipe_disable|comments" -- mealie/services mealie/routes mealie/schema/recipe/recipe.py mealie/routes/spa | head -40; cat docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md | sed -n 45,200p
````
<details><summary>result, 20428 chars</summary>

````
import shutil
from functools import cached_property

from fastapi import Depends, File, Form, HTTPException
from pydantic import UUID4

from mealie.lang.providers import get_locale_provider
from mealie.repos.all_repositories import get_repositories
from mealie.routes._base import BaseCrudController, controller
from mealie.routes._base.mixins import HttpRepo
from mealie.routes._base.permissions import forbidden
from mealie.routes._base.routers import MealieCrudRoute, UserAPIRouter
from mealie.schema.recipe.recipe_timeline_events import (
    RecipeTimelineEventCreate,
    RecipeTimelineEventIn,
    RecipeTimelineEventOut,
    RecipeTimelineEventPagination,
    RecipeTimelineEventUpdate,
    TimelineEventImage,
    TimelineEventType,
)
from mealie.schema.recipe.request_helpers import UpdateImageResponse
from mealie.schema.response.pagination import PaginationQuery
from mealie.services import urls
from mealie.services.event_bus_service.event_types import EventOperation, EventRecipeTimelineEventData, EventTypes
from mealie.services.recipe.recipe_data_service import RecipeDataService

router = UserAPIRouter(route_class=MealieCrudRoute, prefix="/timeline/events")


@controller(router)
class RecipeTimelineEventsController(BaseCrudController):
    @cached_property
    def repo(self):
        return self.repos.recipe_timeline_events

    @cached_property
    def group_recipes(self):
        return get_repositories(self.session, group_id=self.group_id, household_id=None).recipes

    @cached_property
    def mixins(self):
        return HttpRepo[RecipeTimelineEventCreate, RecipeTimelineEventOut, RecipeTimelineEventUpdate](
            self.repo,
            self.logger,
            self.registered_exceptions,
        )

    def _check_event_belongs_to_user(self, item_id: UUID4) -> RecipeTimelineEventOut:
        event = self.mixins.get_one(item_id)
        if event.user_id != self.user.id and not self.user.admin:
            raise forbidden("Timeline event does not belong to user")
        return event

    def _translate_event_subject(self, event: RecipeTimelineEventOut) -> None:
        """Translate auto-generated event subjects into the request's locale.

        - ``system`` events store a bare i18n key (e.g. ``recipe.recipe-created``).
        - ``info`` events store ``<i18n-key>|<name>`` (e.g. ``recipe.made-this-for-dinner|Alice``).

        Falls back to en-US when the requested locale has not been translated yet.
        Events with plain-text subjects (crea
... [17928 more characters]
````
</details>

**14. MarkChapter** 
````
{
 "title": "Spec edits"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**15. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit_spec.py <<'EOF'
import re,pathlib
def sub(f,old,new):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(old)==1,(f,old,s.count(old)); p.write_text(s.replace(old,new))
def drop(f,heading):
    """remove a heading with its body, up to the next heading"""
    p=pathlib.Path(f); s=p.read_text()
    m=list(re.finditer(r'(?m)^(#+) '+re.escape(heading)+r'\n',s)); assert len(m)==1,(f,heading)
    n=re.compile(r'(?m)^#+ ').search(s,m[0].end())
    s=s[:m[0].start()]+(s[n.start():] if n else '')
    p.write_text(s.rstrip('\n')+'\n')

R='product/cooking/recipes/'
S=R+'comments-ratings-sharing/'
g=R+'general.md'
drop(g,'Where comments are switched off, nobody writes')
sub(g,'## Rules\n\n','''## Rules

### Recipes have no comments

No page shows or takes a comment on a recipe, no API call or answer carries one, no file the product writes holds one, and there is no setting about them.
Comments written earlier are deleted, and restoring a backup or importing a file that holds some brings none in.
Timeline events, including those of type comment and the text typed into Made this, are not comments in this sense.

''')
sub(g,'### Remarks from the source become notes, not comments','### Remarks from the source become notes')
sub(g,", and writes no comments.",".")

g=S+'general.md'
sub(g,'# Rules for comments, timeline,','# Rules for timeline,')
sub(g,'Comments, timeline events, ratings and favourites that','Timeline events, ratings and favourites that')
sub(g,'### Comments and timeline events are changed only','### Timeline events are changed only')
sub(g,'A comment or timeline event is changed','A timeline event is changed')
sub(g,'calls for comments, timeline events,','calls for timeline events,')
sub(g,'A new comment or timeline event is stored','A new timeline event is stored')
sub(g,'### Comments, ratings and share links notify nobody','### Ratings and share links notify nobody')
sub(g,'Writing, changing or deleting a comment, rating','Rating')
sub(g,'The text of a comment and the subject','The subject')
sub(g,'### Paged lists of comments and events\n\nThe group-wide lists of comments and of timeline events return','### Paged list of events\n\nThe group-wide list of timeline events returns')
sub(g,'Both paged lists accept','The paged list of events accepts')
sub(g,"other users' comments and events","other users' events")
sub(g,', exactly like one that does not exist, and so does reading such a comment.',', exactly like one that does not exist.')
sub(g,'Adding a comment, a timeline event or','Adding a timeline event or')
sub(g,'Only the rating and favourite calls and the per-recipe comment list take a slug.','Only the rating and favourite calls take a slug.')
sub(g,'### Personal and per-recipe lists are not paged','### Personal lists and share links are not paged')
sub(g,"The comments of one recipe, a user's","A user's")
sub(g,'Deleting a comment or revoking','Revoking')
sub(g,'Posting or deleting a comment, cl
... [3648 more characters]
````
<details><summary>result, 3988 chars</summary>

````
 .../managing-users-and-households.md               |   2 +-
 docs/spec/product/accounts/users/registration.md   |   2 +-
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |  11 +-
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 128 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++-----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 .../timeline-and-last-made.md                      |   4 -
 docs/spec/product/cooking/recipes/general.md       |  12 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../importing/web-pages-and-pasted-input.md        |   2 +-
 .../cooking/recipes/recipe-basics/general.md       |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   6 +-
 docs/spec/product/general.md                       |   3 +-
 docs/spec/stories/cooking/public-access.md         |   2 -
 .../cooking/recipes/comments-ratings-sharing.md    |  16 ---
 docs/spec/technical/queries.md                     |   2 +-
 20 files changed, 48 insertions(+), 228 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:171:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:230:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date wi
... [1488 more characters]
````
</details>

The spec edits are in, and the remaining mentions of "comment" are the new rule, timeline notes and ingredient comments. I'm now reviewing the diff before committing.


**16. Bash** 
````
git diff -U2 -- . ':!*/comments.md'; wc -c docs/spec/product/cooking/recipes/general.md
````
<details><summary>result, 28054 chars</summary>

````
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
index 44cd0d1..9258a5f 100644
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -125,5 +125,5 @@ While any user belongs to it the answer is 400 with the message Cannot delete gr
 #### Defaults of household preferences
 
-An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
+An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets and landscape view all off.
 
 #### AI provider settings are sent complete
diff --git a/docs/spec/product/accounts/users/registration.md b/docs/spec/product/accounts/users/registration.md
index ed691ad..e6146e6 100644
--- a/docs/spec/product/accounts/users/registration.md
+++ b/docs/spec/product/accounts/users/registration.md
@@ -52,5 +52,5 @@ If the registration names a different household, a second one is created and the
 #### The registration switches set preferences
 
-private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
+private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets.
 
 #### A registration raises a user sign-up event
diff --git a/docs/spec/product/cooking/general.md b/docs/spec/product/cooking/general.md
index cc26545..ba844bf 100644
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
@@ -201,5 +201,4 @@ Only a person makes it public, by changing it afterwards.
 
 What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
-Comments that stand directly under a recipe are the one exception, they are meant for its readers.
 
 ### A secret link does not travel on
diff --git a/docs/sp
... [25554 more characters]
````
</details>

**17. Bash** 
````
python3 - <<'EOF'
import pathlib
def sub(f,a,b):
    p=pathlib.Path(f); s=p.read_text(); assert s.count(a)==1,a; p.write_text(s.replace(a,b))
g='docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md'
sub(g,'Rating or marking a recipe, and creating','Rating or marking a recipe and creating')
sub(g,'Clicking a star or a heart, and making','Clicking a star or a heart and making')
sub(g,'### Lists can be filtered and reordered','### The event list can be filtered and reordered')
sub('docs/spec/product/cooking/recipes/general.md','no file the product writes holds one','no export or new backup holds one')
EOF
git add -A docs/spec && git commit -q -m "docs(spec): remove comments on recipes

Nobody can write or read comments on recipes, and existing ones are deleted.

Code: none (follows)
````
<details><summary>result, 176 chars</summary>

````
 .../cooking/recipes/comments-ratings-sharing.md    |  16 ---
 docs/spec/technical/queries.md                     |   2 +-
 20 files changed, 49 insertions(+), 229 deletions(-)
````
</details>

I committed the spec change on this branch with `Code: none (follows)`. The code is untouched and I ran no tests, so the product still has comments until the next session builds this.

The new rule is **"Recipes have no comments"**. It covers pages, API calls and answers, new exports and backups, the comment settings, and deleting existing comments.

What changed beyond your request, most consequential first:

1. **"Where comments are switched off, nobody writes"** is gone. It also barred any other writing on such recipes, and nothing replaces that.
2. **"Recipes have no comments"**: the "disable comments" setting goes too, for both recipes and households.
3. **"Recipes have no comments"**: timeline events, including the "Made this" note, stay. I read them as not being comments, so say if you meant those too.
4. **"Recipes have no comments"**: restoring or importing brings no comments back, but backup files and exports made earlier still contain them.
5. **"Comments"** (stories): its seven goals are removed, including being told when somebody answers.
6. **"Visitors in the web app"** (stories): I removed the goal of reading what others said, because visitors would have nothing left to read.
7. **"All of it"** (comments, ratings and sharing) and **"Planner pages"** (stories): the request works against their goals of reading what others said. I kept both, but only timeline notes and ratings serve them now.
8. **"What people write to each other stays behind the sign-in"**: its one exception, for comments, is gone.

Decisions changed: only **"Additions are looked up across households"**, which no longer mentions comments.

The folder is still named `comments-ratings-sharing`; renaming it could be a separate commit.
