# 0-2 / do


**1. Bash** 
````
git status && git branch --show-current && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md && grep -rniI 'comment' docs/spec
````
<details><summary>result, 27254 chars</summary>

````
On branch change
nothing to commit, working tree clean
change
95644f2 Start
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
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what fo
... [24754 more characters]
````
</details>

**2. Bash** 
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

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat general.md recipes/general.md
````
<details><summary>result, 15591 chars</summary>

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
... [13091 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && ls . ..; cat general.md comments.md
````
<details><summary>result, 13102 chars</summary>

````
.:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

..:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics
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
A page size of -1 returns everything and p
... [10602 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && ls -R technical; cat technical/general*.md technical/queries.md; grep -rniIE 'remark|discuss|conversation|disableComments|feedback|review|repl(y|ies)|answers? (a|an|to)' . | grep -v '^./README' | cut -c1-300
````
<details><summary>result, 12556 chars</summary>

````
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
cat: 'technical/general*.md': No such file or directory
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:115:An empty list answers an empty list and announces nothing.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
./product/cooking/recipes/comments-ratings-sharing/comments.md:5:As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
./product/cooking/recipes/comments-ratings-sharing/comments.md:9:As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
./product/cooking/recipes/comments-ratings-sharing/comments.md:11:As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
./product/cooking/recipes/comments-ratings-sharing/comments.md:15:As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
./product/cooking/recipes/comments-ratings-sharing/comments.md:17:As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
./product/cooking/recipes/comments-ratings-sharing/comments.md:21:### Conversations have one level
./product/cooking/recipes/comments-ratings-sharing/comments.md:23:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in 
... [10056 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie && git grep -nIiE 'disable_?comments' -- mealie frontend/app tests ':!frontend/app/lang' | cut -c1-200; git grep -nIiE 'comment' -- mealie/routes mealie/schema mealie/services mealie/db/models | grep -v '^\S*:\s*#' | cut -c1-160 | head -80
````
<details><summary>result, 10538 chars</summary>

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
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py:142:        sa.Column("recipe_disable_comments", sa.Boolean(), nullable=True),
mealie/alembic/versions/2022-02-21-19.56.24_6b0f5f32d602_initial_tables.py:549:        sa.Column("disable_comments", sa.Boolean(), nullable=True),
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py:115:        "recipe_disable_comments": False,
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py:232:        sa.Column("recipe_disable_comments", sa.Boolean(), nullable=True),
mealie/db/models/group/preferences.py:31:    recipe_disable_comments: Mapped[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/household/preferences.py:40:    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/schema/household/household_preferences.py
... [8038 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && cat timeline-and-last-made.md; cat share-links.md
````
<details><summary>result, 19892 chars</summary>

````
# Timeline and last made

## Goals

As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.

As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.

As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.

As a flatmate I want to see what has been cooked lately across the whole home and beyond, so that I get ideas from what others are making.

As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.

As a cook who made a main dish with its own sauce I want both to count as cooked, so that I do not have to record each part by hand.

As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.

## Rules

### Nothing is recorded as cooked in the future

Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
A mistyped year kept such an entry at the top of the history.

### Timeline photos can be cropped before they are saved

Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.

### Recipe timeline

The dated history of a recipe: its creation, the times it was made, and what people noted.

#### Timeline event: something that happened to a recipe at a time

An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.

#### A new recipe starts its timeline

Creating a recipe adds a system event to it saying that it was created.

#### Adding a timeline event

A user adds an event to a recipe of the group.
It is stored in their name even if the request names another user, and without a time it gets the time of the request.
For a recipe not in the group the answer is 404.

#### Changing or deleting a timeline event

Subject, message and image of an event can be changed; its time stays.
Removing the image deletes its files.
A deleted event is gone.

#### A timeline event can carry an image

An uploaded image is kept with the event, which then says it has one.
Its media address serves it without signing in.

#### Generated event subjects are read in the reader
... [17392 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/technical && cat database.md stored-data.md web-app.md code.md
````
<details><summary>result, 2252 chars</summary>

````
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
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
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -nIiE -B1 -A1 'commenter|people write|judge|writes|what .* said|note' cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md | head -40; sed -n 55,100p cooking/recipes/recipe-basics/recipe-page.md; sed -n 215,230p cooking/recipes/recipe-basics/recipe-page.md; sed -n 55,100p cooking/recipes/recipe-basics/writing-and-deleting.md; sed -n 78,86p cooking/recipes/recipe-basics/general.md; sed -n 45,60p cooking/recipes/importing/migrations-bulk-and-zip.md; sed -n 118,124p cooking/recipes/importing/web-pages-and-pasted-input.md
````
<details><summary>result, 6461 chars</summary>

````
When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.

#### Empty and switched-off parts are not shown

When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

#### Ticking a tool marks it as owned by the household

The tools on a recipe have checkboxes showing whether the user's household owns them.
A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.

#### Writing and removing comments on the page

Members get a comment field whose Submit button is disabled while it holds only blanks.
A Delete button appears on a comment for its author and for admins and deletes without asking.
Comments are not shown in cook mode or in the editor.

### Editing a recipe on its page

The recipe page switches into an editor for the recipe's content, settings, picture and files.

#### Saving from the editor

Save refuses a form that does not validate, such as an empty name.
After success the page returns to reading, and if the name change gave a new slug, the address changes to it.

#### Changing the owner in the editor

The owner field lists users with their household's name.
It is enabled only for the current owner and admins.

#### Only the owner can switch the lock

In the recipe settings the Locked switch is disabled for everyone but the owner.
The public switch notes that group and household privacy also decide whether the recipe is visible.

#### Pasting an image asks before using it

While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation.
Further pastes are ignored while that upload runs.

#### Adding ingredients

A member adds an empty row, a row that refers to another recipe (with quantity 1), or many at once.

#### Rating with stars

Members rate in whole stars, and clicking the current rating again removes it.
They see their own rating, empty if they have none; visitors see the average, with halves.

#### I Made This

The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
Last made moves only if the date is later.
The result is reported, including when only the image failed.

#### Recording linked recipes too

The dialog lists recipes used as ingredients, unticked.
Each ticked on
... [3961 more characters]
````
</details>

**10. Bash** 
````
sed -n 30,50p general.md; sed -n 45,70p cooking/households/preferences-and-profile.md; sed -n 150,162p cooking/households/preferences-and-profile.md; sed -n 180,196p cooking/public-access/visitors-in-the-web-app.md; sed -n 182,190p cooking/public-access/exploring-public-groups.md; grep -rniE 'print|timeline|without sign|author' cooking/recipes/recipe-basics/recipe-page.md cooking/public-access accounts | head -40
````
<details><summary>result, 10181 chars</summary>

````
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

### Household statistics count the household's recipes and members

GET /api/households/statistics gives any member th
... [7681 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && cat > /tmp/edit.py <<'EOF'
import pathlib,re
R=pathlib.Path("docs/spec/product")
def sub(f,old,new):
    p=R/f if not f.startswith("docs/") else pathlib.Path(f)
    s=p.read_text(); assert s.count(old)==1,(f,old,s.count(old)); p.write_text(s.replace(old,new))
def drop(f,heading):
    p=R/f; s=p.read_text()
    pat=r"(?ms)^#### "+re.escape(heading)+r"\n.*?(?=^#{1,4} |\Z)"
    s,n=re.subn(pat,"",s); assert n==1,(f,heading); p.write_text(s.rstrip("\n")+"\n")

g="general.md"
sub(g,"\nComments keep their older field user.","")
sub(g,"leaves their comments, timeline events,","leaves their timeline events,")

c="cooking/general.md"
sub(c,"link previews.\nComments that stand directly under a recipe are the one exception, they are meant for its readers.","link previews.")
sub(c,"### Members change and remove what they entered themselves","""### Recipes have no comments

Nobody can write or read a comment on a recipe, in the app or through the API.
The product keeps none: those already stored are deleted, and an import or a restored backup brings none.
The message of a timeline event is not such a comment, also on an event of type comment.

### Members change and remove what they entered themselves""")

r="cooking/recipes/general.md"
sub(r,"\nThe older call for a new comment doesn't check that yet.","")
sub(r,"### Remarks from the source become notes, not comments","### Remarks from the source become notes")
sub(r,"in the note's title if there is one, and writes no comments.","in the note's title if there is one.")

d="cooking/recipes/comments-ratings-sharing/"
a=d+"general.md"
for o,n in [
 ("# Rules for comments, timeline, ratings and share links","# Rules for timeline, ratings and share links"),
 ("Comments, timeline events, ratings and favourites that people add to recipes,","Timeline events, ratings and favourites that people add to recipes,"),
 ("### Comments and timeline events are changed only by their author or an admin\n\nA comment or timeline event is","### Timeline events are changed only by their author or an admin\n\nA timeline event is"),
 ("The calls for comments, timeline events,","The calls for timeline events,"),
 ("A new comment or timeline event is stored","A new timeline event is stored"),
 ("### Comments, ratings and share links notify nobody\n\nWriting, changing or deleting a comment, rating or","### Ratings and share links notify nobody\n\nRating or"),
 ("The text of a comment and the subject and message of a timeline event have","The subject and message of a timeline event have"),
 ("### Paged lists of comments and events\n\nThe group-wide lists of comments and of timeline events return","### Paged list of events\n\nThe group-wide list of timeline events returns"),
 ("Both paged lists accept","The paged list of events accepts"),
 ("other users' comments and events only","other users' events only"),
 ("answers 404, exactly like one that does not exist, and so does reading such a comment.","answers 404, exactly l
... [3575 more characters]
````
<details><summary>result, 8224 chars</summary>

````
 docs/spec/product/cooking/general.md               |   7 +-
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  52 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |   3 +-
 docs/spec/technical/queries.md                     |   2 +-
 13 files changed, 41 insertions(+), 210 deletions(-)
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (sys
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, el
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', th
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <t
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialo
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:217:The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an o
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:185:A PUT without settings, and a PATCH or PUT with only some o
... [5724 more characters]
````
</details>

I've made the spec edits and written one open question, about the "comments off" switch. Now I'm reviewing the diff before committing.


**12. Bash** 
````
git diff -U1 -- docs/spec ':!*comments.md' | grep -E '^[-+@]|^diff' | cut -c1-200; ls .github/workflows | grep -i spec
````
<details><summary>result, 15040 chars</summary>

````
diff --git a/docs/spec/product/cooking/general.md b/docs/spec/product/cooking/general.md
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
@@ -12,2 +12,8 @@ As a teenager helping in the family kitchen I want to be able to add my own idea
+### Recipes have no comments
+
+Nobody can write or read a comment on a recipe, in the app or through the API.
+The product keeps none: those already stored are deleted, and an import or a restored backup brings none.
+The message of a timeline event is not such a comment, also on an event of type comment.
+
@@ -210,3 +216,2 @@ Only a person makes it public, by changing it afterwards.
-Comments that stand directly under a recipe are the one exception, they are meant for its readers.
diff --git a/docs/spec/product/cooking/households/preferences-and-profile.md b/docs/spec/product/cooking/households/preferences-and-profile.md
--- a/docs/spec/product/cooking/households/preferences-and-profile.md
+++ b/docs/spec/product/cooking/households/preferences-and-profile.md
@@ -153,7 +153,2 @@ The meal planner's weeks and the date pickers for planning, last made, share exp
-#### Household switches comments off
-
-While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
-Otherwise the recipe's own setting decides.
-
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -185,3 +185,3 @@ A cookbook that is unknown or not public answers 404.
-The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps and comments.
+The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients and steps.
diff --git a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
@@ -184,11 +184,2 @@ A scale given in the address applies to anyone, if it is a positive number.
-#### Visitors read comments but cannot write
-
-A visitor sees a recipe's comments without a box to write one.
-Comments 
... [12540 more characters]
````
</details>

**13. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove recipe comments

The owner removes comments on recipes. The spec now says that nobody can
write or read them, and that the product keeps none. All other functions stay.

docs/spec/open.md asks what happens to the "comments off" switch.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 56 chars</summary>

````
3c95e82 docs(spec): remove recipe comments
95644f2 Start
````
</details>

I've removed comments from the spec and committed it on this branch (`3c95e82`, `Code: none (follows)`). No code has changed. One question is waiting for you in `docs/spec/open.md`, and CI stays red until you answer it there.

**The question:** should the "comments off" switch stay? The spec says a recipe with it on accepts nothing that people write. It also says the "Made this" dialog stays available there, and today the app does accept those entries. I left both entries and the setting in place until you decide.

What the spec now says beyond your request:
- **Recipes have no comments:** timeline messages stay, including "comment"-type events and the text box in "Made this". If you count those as comments on recipes too, say so.
- **Recipes have no comments:** restoring an old backup or importing a file doesn't bring comments back.
- **What people write to each other stays behind the sign-in:** there's no longer any exception, because the only one was comments.
- **Removed with the comments page:** the wish to be told about answers and the one-level reply rule, neither of which the app seems to offer today.

One decision changed: **Additions are looked up across households** no longer mentions comments.
