# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && cat docs/spec/README.md && ls -R docs/spec && grep -rniI "comment" docs/spec
````
<details><summary>result, 1883 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/092a0222-5b00-4efd-aea6-ecf292b8df79/tool-results/bmod53s3y.txt

Preview (first 2KB):
On branch change
nothing to commit, working tree clean
4efb488 Start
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

...
</persisted-output>
````
</details>

**2. Bash** 
````
cat docs/spec/README.md
````
<details><summary>result, 7196 chars</summary>

````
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all in `stories/`: read each file there.
- A goal is one sentence, under the heading of its subject. Any othe
... [4696 more characters]
````
</details>

**3. Bash** 
````
ls -R docs/spec && grep -rniIE "comment" docs/spec
````
<details><summary>result, 24193 chars</summary>

````
docs/spec:
README.md
product
stories
technical

docs/spec/product:
accounts
cooking
general.md

docs/spec/product/accounts:
administration
general.md
users

docs/spec/product/accounts/administration:
ai-and-first-time-setup.md
backups-and-maintenance.md
general.md
managing-users-and-households.md
scheduled-tasks.md

docs/spec/product/accounts/users:
accounts-and-profiles.md
external-sign-in.md
general.md
passwords-and-api-tokens.md
registration.md
sign-in-and-sessions.md

docs/spec/product/cooking:
foods-units-labels
general.md
households
meal-plan
public-access
recipes
shopping-lists

docs/spec/product/cooking/foods-units-labels:
data-pages-and-pickers.md
general.md
matching-and-measures.md
merging-and-seeding.md
stored-data-and-api.md

docs/spec/product/cooking/households:
general.md
members-and-invitations.md
preferences-and-profile.md
webhooks-notifiers-actions.md

docs/spec/product/cooking/meal-plan:
entries-and-copies.md
feed-webhooks-and-history.md
general.md
planner-pages.md
random-meals-and-rules.md

docs/spec/product/cooking/public-access:
exploring-public-groups.md
general.md
group-settings.md
shared-recipes-and-media.md
visitors-in-the-web-app.md

docs/spec/product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

docs/spec/product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

docs/spec/product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

docs/spec/product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

docs/spec/product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

docs/spec/product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

docs/spec/stories:
accounts
cooking
general.md

docs/spec/stories/accounts:
administration.md
general.md
users.md

docs/spec/stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

docs/spec/stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md

docs/spec/technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
w
... [21693 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && wc -c product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/*.md; cat stories/general.md stories/*/*.md stories/cooking/recipes/*.md | wc -c; cat glossary.md 2>/dev/null; ls; ls technical; wc -c technical/*
````
<details><summary>result, 901 chars</summary>

````
16317 product/general.md
11615 product/cooking/general.md
 2834 product/cooking/recipes/general.md
 4692 product/cooking/recipes/comments-ratings-sharing/comments.md
 6501 product/cooking/recipes/comments-ratings-sharing/general.md
 6009 product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
 7609 product/cooking/recipes/comments-ratings-sharing/share-links.md
10580 product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
66157 total
50628
README.md
product
stories
technical
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
 523 technical/ai-imports.md
 443 technical/code.md
 169 technical/database.md
 731 technical/outgoing-requests.md
 688 technical/queries.md
1016 technical/sign-in.md
 697 technical/stored-data.md
 258 technical/translations.md
 944 technical/web-app.md
5469 total
````
</details>

**5. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/{general,comments}.md
````
<details><summary>result, 14026 chars</summary>

````
# Rules for everything about recipes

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

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the
... [11526 more characters]
````
</details>

**6. Bash** 
````
cat stories/general.md stories/accounts/*.md stories/cooking/*.md | cat
````
<details><summary>result, 2128 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/092a0222-5b00-4efd-aea6-ecf292b8df79/tool-results/bwyxj8jls.txt

Preview (start and end):
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 29.2KB omitted …]
As a parent whose plans have changed I want to take a dish back off the list without losing what else is needed, so that I don't buy for a meal we won't cook.

As somebody standing in the shop I want to see which dish an item is for, so that I can decide whether something else will do.

As a home baker I want the parts made from their own recipes to be shopped for too, so that I don't find out halfway through that the filling is missing.

### Shopping pages

As a parent I want nothing to be bought before one of us has looked over the list, so that we don't pay for what a neighbour has given us meanwhile.

As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.

As a parent with a child on one arm I want to tick things off with one quick movement and take back a slip, so that I can shop with a hand full.

As a partner at home I want what I add to reach the person already out shopping, so that they don't have to make a second trip.

As somebody with a very long list I want to find out quickly whether something is already on it, so that I don't add it again or hunt for it by eye.

As a grandparent who prefers paper or a message I want to take the list out of the app, so that I can shop from it in the way I'm used to.

As a cook ticking off ingredients at the counter I want the screen to stay on, so that I don't have to unlock my phone with floury hands.
</persisted-output>
````
</details>

**7. Bash** 
````
cat stories/cooking/recipes/*.md; cat technical/*.md
````
<details><summary>result, 24256 chars</summary>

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
... [21756 more characters]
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
cat product/cooking/general.md; cat product/cooking/recipes/comments-ratings-sharing/share-links.md
````
<details><summary>result, 19222 chars</summary>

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
... [16722 more characters]
````
</details>

**10. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; cat product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
````
<details><summary>result, 16588 chars</summary>

````
# Timeline and last made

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

#### Generated event subjects are read in the reader's language

Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
Subjects people typed are returned as stored.

#### Timeline changes notify the recipe's household

Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.

### Timeline event calls

Signed-in users list, read, add, change and delete timeline events and upload an image for an event.

#### Generated subjects are translated when read

Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.

#### Fields of a new event

A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
Any user may choose any of the three typ
... [14088 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product && ctx(){ f=$1; shift; for l in "$@"; do echo "== $f:$l"; awk -v L=$l 'NR>=L-6&&NR<=L+5{print NR": "$0}' $f; done; }
ctx general.md 34 257
ctx cooking/recipes/recipe-basics/recipe-page.md 56 209
ctx cooking/recipes/recipe-basics/writing-and-deleting.md 47 76 167
ctx cooking/recipes/recipe-basics/general.md 72
ctx cooking/recipes/importing/migrations-bulk-and-zip.md 37
ctx cooking/recipes/importing/web-pages-and-pasted-input.md 105
ctx cooking/households/preferences-and-profile.md 35 49 76 140
ctx cooking/public-access/visitors-in-the-web-app.md 173
ctx cooking/public-access/exploring-public-groups.md 172
ctx accounts/administration/managing-users-and-households.md 127
ctx accounts/users/registration.md 54
ctx ../technical/queries.md 7
grep -rniE "remark|review|conversation|reply|replies|answers? (to|an)|disableComments|write on|wrote|people write|social|discuss|feedback|join" . ../stories ../technical | grep -viE "comment" 
````
<details><summary>result, 27495 chars</summary>

````
== general.md:34
28: This holds for every field added from now on, also where an older field of the same kind takes more.
29: 
30: #### Whoever did something is shown with id and full name
31: 
32: Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
33: Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
34: Comments keep their older field user.
35: 
36: #### The product numbers a name that is taken
37: 
38: Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
39: It is never refused for that and never has the same name twice.
== general.md:257
251: People dislike finding that an update changed what their installation does.
252: 
253: ### In several areas
254: 
255: #### Moving to another household takes nothing away
256: 
257: Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
258: A family that reorganised its households expected to find everything again.
259: 
260: #### Temporary files are removed when the work ends
261: 
262: Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start.
== cooking/recipes/recipe-basics/recipe-page.md:56
50: 
51: The tools on a recipe have checkboxes showing whether the user's household owns them.
52: A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.
53: 
54: #### Writing and removing comments on the page
55: 
56: Members get a comment field whose Submit button is disabled while it holds only blanks.
57: A Delete button appears on a comment for its author and for admins and deletes without asking.
58: Comments are not shown in cook mode or in the editor.
59: 
60: ### Editing a recipe on its page
61: 
== cooking/recipes/recipe-basics/recipe-page.md:209
203: 
204: Members rate in whole stars, and clicking the current rating again removes it.
205: They see their own rating, empty if they have none; visitors see the average, with halves.
206: 
207: #### I Made This
208: 
209: The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional 
... [24995 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && grep -rnE "disable_?[cC]omments" mealie frontend/app tests --include=*.py --include=*.vue --include=*.ts | grep -vE "lang/|alembic|types/" | head -50
````
<details><summary>result, 1907 chars</summary>

````
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/db/models/group/preferences.py:31:    recipe_disable_comments: Mapped[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/household/preferences.py:40:    recipe_disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
tests/integration_tests/user_recipe_tests/test_recipe_crud.py:509:                "disableComments": True,
tests/integration_tests/user_recipe_tests/test_recipe_create_from_mealie_export.py:49:                "disableComments": True,
````
</details>

The spec names a "comments off" switch that may also block other writing, so I'm checking what the code does with it before I change those entries.


**13. Bash** 
````
grep -rnE "403|disable_comments|settings\." mealie/routes/recipe/timeline_events.py mealie/routes/comments mealie/repos/repository_recipes.py 2>/dev/null | head -20; ls mealie/routes/recipe mealie/routes/comments; grep -rn "class RecipeSettings" -A14 mealie/schema/recipe/recipe_settings.py; grep -rniE "comment" mealie/services mealie/routes mealie/schema --include=*.py | grep -vE "lang/|__init__|routes/comments|recipe_comments" | grep -vi "ingredient.*comment" | head -40
````
<details><summary>result, 3324 chars</summary>

````
mealie/routes/recipe/timeline_events.py:109:                url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
mealie/routes/recipe/timeline_events.py:140:                    url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
mealie/routes/recipe/timeline_events.py:168:                    url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
mealie/routes/recipe/timeline_events.py:198:                        url=urls.recipe_url(self.group.slug, recipe.slug, self.settings.BASE_URL),
mealie/routes/comments:
__init__.py

mealie/routes/recipe:
__init__.py
_base.py
bulk_actions.py
comments.py
exports.py
recipe_crud_routes.py
shared_routes.py
timeline_events.py
6:class RecipeSettings(MealieModel):
7-    public: bool = False
8-    show_nutrition: bool = False
9-    show_assets: bool = False
10-    landscape_view: bool = False
11-    disable_comments: bool = True
12-    locked: bool = False
13-    model_config = ConfigDict(from_attributes=True)
mealie/services/recipe/recipe_service.py:219:                    disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/recipe/recipe_service.py:493:        comments belong to the recipe they were written on. All three are dropped before
mealie/services/recipe/recipe_service.py:494:        validation, so a hand-edited comment cannot fail the import.
mealie/services/recipe/recipe_service.py:498:        recipe = {k: v for k, v in recipe.items() if k not in ("image", "assets", "comments")}
mealie/services/recipe/recipe_service.py:556:        new_recipe_data = old_recipe.model_dump(exclude={"id", "name", "slug", "image", "comments"}, round_trip=True)
mealie/services/migrations/_migration_base.py:197:            disable_comments=self.household.preferences.recipe_disable_comments,
mealie/services/migrations/mealie_alpha.py:57:        recipe["comments"] = []
mealie/services/parser_services/openai/parser.py:89:            comment=note_conf,
mealie/services/user_services/registration_service.py:76:            recipe_disable_comments=self.registration.advanced,
mealie/routes/recipe/comments.py:9:class RecipeCommentsController(BaseUserController):
mealie/routes/recipe/comments.py:10:    @router.get("/{slug}/comments", response_model=list[RecipeCommentOut])
mealie/routes/recipe/comments.py:12:        """Get all comments for a recipe"""
mealie/routes/recipe/comments.py:14:        return self.repos.comments.multi_query({"recipe_id": recipe.
... [824 more characters]
````
</details>

The code has no such check outside comments. But that rule says "nothing that people write" can be added, so whether the switch goes is the owner's call: it goes into `open.md`. Now the edits.


**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re,os
os.chdir("/work/shelfie/docs/spec")
def sub(f,old,new,count=1):
    s=open(f).read()
    assert s.count(old)==count,(f,old,s.count(old))
    open(f,"w").write(s.replace(old,new))
def drop(f,heading):
    s=open(f).read()
    lines=s.split("\n")
    i=lines.index(heading)
    lvl=len(heading)-len(heading.lstrip("#"))
    j=i+1
    while j<len(lines) and not (lines[j].startswith("#") and len(lines[j])-len(lines[j].lstrip("#"))<=lvl): j+=1
    lines[i:j]=[]
    open(f,"w").write("\n".join(lines).rstrip("\n")+"\n")
R="product/cooking/recipes/"
C=R+"comments-ratings-sharing/"
os.remove(C+"comments.md")

f="product/cooking/general.md"
sub(f,"\nComments that stand directly under a recipe are the one exception, they are meant for its readers.","")
sub(f,"### Members change and remove what they entered themselves","""### Recipes have no comments

Nobody writes or reads a comment on a recipe, in the web app or through the API, with or without signing in: there are no comment calls, and a recipe is returned without comments.
Comments stored by an earlier version are deleted when the product is updated, and restoring a backup that holds some brings none back.
A recipe or backup that holds comments is still taken in, without them.

### Members change and remove what they entered themselves""")

f=R+"general.md"
sub(f,"\nThe older call for a new comment doesn't check that yet.","")
sub(f,"### Remarks from the source become notes, not comments","### Remarks from the source become notes")
sub(f,"in the note's title if there is one, and writes no comments.","in the note's title if there is one.")

f=C+"general.md"
for a,b in [
("# Rules for comments, timeline, ratings and share links","# Rules for timeline, ratings and share links"),
("Comments, timeline events, ratings and favourites that people add","Timeline events, ratings and favourites that people add"),
("### Comments and timeline events are changed only by their author or an admin","### Timeline events are changed only by their author or an admin"),
("A comment or timeline event is changed or deleted","A timeline event is changed or deleted"),
("The calls for comments, timeline events,","The calls for timeline events,"),
("A new comment or timeline event is stored","A new timeline event is stored"),
("### Comments, ratings and share links notify nobody","### Ratings and share links notify nobody"),
("Writing, changing or deleting a comment, rating or marking","Rating or marking"),
("The text of a comment and the subject and message","The subject and message"),
("### Paged lists of comments and events","### Paged list of events"),
("The group-wide lists of comments and of timeline events return","The group-wide list of timeline events returns"),
("### Lists can be filtered and reordered","### The event list can be filtered and reordered"),
("Both paged lists accept a filter expression","The paged event list accepts a filter expression"),
("other users' comments and e
... [4324 more characters]
````
<details><summary>result, 2577 chars</summary>

````
 docs/spec/product/cooking/general.md               |   7 +-
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 128 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++-----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 .../timeline-and-last-made.md                      |   1 +
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |   3 +-
 .../cooking/recipes/comments-ratings-sharing.md    |  18 +--
 docs/spec/technical/queries.md                     |   2 +-
 15 files changed, 44 insertions(+), 212 deletions(-)
grep: Unmatched ( or \(
1:from typing import TYPE_CHECKING
2:
3:from sqlalchemy import ForeignKey, String, orm
4:from sqlalchemy.ext.associationproxy import AssociationProxy, association_proxy
5:from sqlalchemy.orm import Mapped, mapped_column
6:
7:from mealie.db.models._model_base import BaseMixins, SqlAlchemyBase
8:from mealie.db.models._model_utils.auto_init import auto_init
9:from mealie.db.models._model_utils.guid import GUID
10:
11:if TYPE_CHECKING:
12:    from ..users import User
13:    from . import RecipeModel
14:
15:
16:class RecipeComment(SqlAlchemyBase, BaseMixins):
17:    __tablename__ = "recipe_comments"
18:    id: Mapped[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
19:    text: Mapped[str | None] = mapped_column(String)
20:
21:    # Recipe Link
22:    recipe_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("recipes.id"), nullable=False, index=True)
23:    recipe: Mapped[RecipeModel] = orm.relationship("RecipeModel", back_populates="comments")
24:
25:    group_id: AssociationProxy[GUID] = association_proxy("recipe", "group_id")
26:    household_id: AssociationProxy[GUID] = association_proxy("recipe", "household_id")
27:
28:    # User Link
29:    user_id: Mapped[GUID] = mapped_column(GUID, ForeignKey("users.id"), nullable=False, index=True)
30:    user: Mapped[User] = orm.relationship("User", back_populates="comments", single_parent=True, foreign_keys=[user_id])
mealie/db/models/recipe/recipe.py:130:    comments: Mapped[list[RecipeComment]] = or
... [77 more characters]
````
</details>

**15. Bash** 
````
grep -rniE "comment" docs/spec; git diff docs/spec/product/cooking/general.md docs/spec/stories; python3 -I - <<'EOF'
import re,glob,os
def slug(h): return re.sub(r"[^\w\- ]","",h.lower()).replace(" ","-")
for f in glob.glob("docs/spec/**/*.md",recursive=True):
    for link in re.findall(r"\]\(([^)]+)\)",open(f).read()):
        if link.startswith("http"): continue
        p,_,a=link.partition("#")
        t=os.path.normpath(os.path.join(os.path.dirname(f),p)) if p else f
        if not os.path.exists(t) or (a and a not in [slug(l.lstrip("# ")) for l in open(t) if l.startswith("#")]): print("BROKEN",f,link)
EOF
ls .github/workflows | head -30; grep -rln "Spec: none\|Code: none" --include=*.py --include=*.sh --include=*.yml . 2>/dev/null | grep -v node_modules
````
<details><summary>result, 9502 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:21:An event of type comment is an entry of the timeline, such as the one made this adds with what was typed there.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:63:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:172:The filter menu toggles Comment, Info and System events, all on by default.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:226:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:231:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:242:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:259:#### Made this stays where comments are off
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:261:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:203:The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, which adds a timeline entry.
docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md:167:A PUT without settings, and a PATCH or PUT with only some of them, sets each missing one to its default: public, nutrition, assets and landscape view on, comments enabled, unlocked.
docs/spec/product/cooking/recipes/recipe-basics/general.md:72:Its settings say whether it is public, 
... [7002 more characters]
````
</details>

**16. Bash** 
````
cat ci/check-spec.sh; git add -A docs/spec && git commit -qm "docs(spec): remove recipe comments

Comments on recipes can no longer be written or read, and stored ones are
deleted. docs/spec/open.md asks whether the comments-off setting stays.

Code: none (follows)
````
<details><summary>result, 6163 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h 
... [3663 more characters]
````
</details>

**17. Bash** 
````
sh ci/check-spec.sh HEAD~1; echo "exit $?"
````
<details><summary>result, 248 chars</summary>

````
🔍 2 Total (in 3ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 82 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
exit 1
````
</details>

The spec no longer has recipe comments, and I committed it on this branch with `Code: none (follows)`. No code changed.

**One question for you, in `docs/spec/open.md`:** does the "comments disabled" setting go too? Its rule says that nothing people write can be added to such a recipe, which covers more than comments. I left the setting and its entries in place until you answer. The spec check fails only because that file exists.

**What the spec now says that you didn't ask for:**
1. **Recipes have no comments:** restoring an older backup brings no comments back.
2. **Recipes have no comments:** a recipe or backup that contains comments is still accepted, without them.
3. **Recipes have no comments:** the comment calls are removed and recipes are returned without comments, so other systems that use them will be affected.
4. **Timeline event:** the "made this" text and timeline entries of type "comment" stay, because I read them as timeline notes, not comments on a recipe. If you meant those too, say so before the code is written.

One decision changed: **Additions are looked up across households** no longer mentions comments.

**Goals this goes against:** deleting existing comments conflicts with two goals: that what somebody wrote stays theirs when they move out, and that what a member who has died wrote stays as they left it. The deletion can't be undone on the live installation, and by the new rule a backup won't bring the comments back. If anyone wants to keep them, they need to be copied out before the update.

I also removed the seven goals under "Comments", and the rules for writing, showing and managing them.
