# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md; ls -R docs/spec; git status; git log --oneline | head -15; grep -rniI comment docs/spec
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (29.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d1e966d-f0f5-4830-afbe-48dbe2dd9c15/tool-results/b012m0amq.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/README.md"
}
````
<details><summary>result, 5978 chars</summary>

````
1	# The spec
2	
3	## Four levels
4	
5	| | Level | Says | Stands in | Decided by |
6	|---|---|---|---|---|
7	| Why | **Goal** | who wants what, and what for | `stories/`, under `## Goals` | the owner |
8	| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
9	| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
10	| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |
11	
12	Every statement stands on one level. Take the first question that you answer with yes:
13	
14	1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
15	2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
16	3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
17	4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
18	5. None of these: leave it to the code, such as names, files, structure and steps.
19	
20	A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.
21	
22	## How these files work
23	
24	- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `stories/` has a file for each part of the product, with a heading for each subject. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
25	- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
26	- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user wou
... [3478 more characters]
````
</details>

**3. Bash** 
````
ls -R docs/spec; git status --short --branch; git log --oneline | head -8
````
<details><summary>result, 2533 chars</summary>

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
... [33 more characters]
````
</details>

**4. Bash** 
````
grep -rniIE "comment|kommentar" docs/spec
````
<details><summary>result, 21683 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:171:The filter menu toggles Comment, Info and System events, all on by default.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:230:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:258:#### Made this stays where comments are off
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:260:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:1:# Comments
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:7:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:10:### Comments are left out of print
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:12:The comment section of a recipe page is not printed.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:14:### Recipe comments
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:18:#### Comment: a text a user wrote on a recipe
docs/spec/product/co
... [19183 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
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

**6. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat general.md
````
<details><summary>result, 11613 chars</summary>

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
... [9113 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat general.md comments-ratings-sharing/general.md
````
<details><summary>result, 9334 chars</summary>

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
... [6834 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && cat comments.md; cat ../../../../stories/general.md ../../../../stories/cooking/general.md ../../../../stories/cooking/recipes/general.md ../../../../stories/cooking/recipes/comments-ratings-sharing.md
````
<details><summary>result, 11077 chars</summary>

````
# Comments

## Rules

### Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
Deeper ones can't be read on a phone.

### Comments are left out of print

The comment section of a recipe page is not printed.

### Recipe comments

Written remarks on a recipe.

#### Comment: a text a user wrote on a recipe

A comment belongs to one recipe and one author and has a text.
The text is stored without surrounding whitespace and is never empty.

#### Writing a comment

When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
For a recipe outside the group the answer is 404 and nothing is stored.

#### Changing or deleting a comment

Changing a comment replaces its text only; recipe and author stay.
A deleted comment is gone.

#### Switching comments off hides them in the app only

A new recipe takes the household's setting for disabling comments.
Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.

#### Comments stay on the recipe they were written on

A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.

### Comment calls

Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.

#### Answer to a new comment

A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
A missing recipe id or a text of only whitespace answers 422.

#### What a comment tells about its author

Each returned comment carries the author's user id, username, full name and whether the author is an administrator.

#### Comments of one recipe

The comments of one recipe can be asked for by the recipe's slug.
This list is not paged and has no promised order.

#### Per-recipe list only works in one's own household

Asking for the comments of one recipe by slug finds only recipes of the user's household.
For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.

#### Reading one comment

One comment is read by its id.
An unknown id or a comment of another group answers 404.

#### Body of a comment change

A change needs both the comment id and the n
... [8577 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/technical && cat queries.md stored-data.md database.md code.md web-app.md translations.md
````
<details><summary>result, 3198 chars</summary>

````
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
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
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Web app

## Decisions

### Household preferences are fetched again on entry

The household settings page and the meal planner fetch the household again each time they are entered, although the web app already holds it.

Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.

### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the clic
... [698 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && grep -rniE "disable_?comments|recipe_disable_comments" mealie frontend/app tests --exclude-dir=lang --exclude-dir=node_modules | grep -v "alembic/versions" | head -60; grep -rniE "comment" mealie --include=*.py -l | head -60
````
<details><summary>result, 4215 chars</summary>

````
grep: tests/data/backups/backup-version-1d9a002d7234-1.zip: binary file matches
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
frontend/app/lib/api/types/household.ts:156:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:181:  recipeDisableComments: boolean;
frontend/app/lib/api/types/household.ts:207:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:218:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:495:  disableComments?: boolean;
frontend/app/lib/api/types/recipe.ts:35:  disableComments?: boolean;
frontend/app/tests/factories.ts:237:    recipeDisableComments: false,
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:270:  household.value?.preferences?.recipeDisableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue:106:    key: "recipeDisab
... [1715 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "remark|what (people|somebody|others|the others) |write[sn]? |wrote|written|conversation|answers? (to|a )?(question)|chatter|additions|disableComments|switch(ed)? .*off" . | grep -viE "comments\.md|^./README" 
````
<details><summary>result, 20776 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:Saved query filters that name the deleted one are not rewritten.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:17:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:55:#### The parsed filter keeps $NOW as written
./product/cooking/recipes/cookbooks-organizers/query-filters.md:57:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:67:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:169:The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:175:Why: The builder hands on a filter only when every row can be written into it.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:278:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
./product/cooking/recipes/cookbooks-organizers/general.md:26:A phone with an old list scrambled what somebody else had just arranged.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:16:The dated history of a recipe: its creation, the times it was made, and what people noted.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:45:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:58:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:172:A badge on the Filter button counts the types switched off.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:231:The subject is written in the app language of the person submitting.
./product/cooki
... [18276 more characters]
````
</details>

**12. Bash** 
````
p() { echo "=== $1 $2"; sed -n "$2p" "$1"; }; R=product/cooking/recipes; p $R/comments-ratings-sharing/timeline-and-last-made.md 254,266; p $R/comments-ratings-sharing/share-links.md 48,58; p $R/comments-ratings-sharing/share-links.md 100,112; p $R/comments-ratings-sharing/share-links.md 175,195; p $R/recipe-basics/recipe-page.md 46,64; p $R/recipe-basics/writing-and-deleting.md 40,80; p $R/recipe-basics/writing-and-deleting.md 162,170; p $R/recipe-basics/general.md 68,76; p $R/importing/migrations-bulk-and-zip.md 30,40; p $R/importing/web-pages-and-pasted-input.md 100,108; p product/cooking/public-access/visitors-in-the-web-app.md 165,182; p stories/cooking/meal-plan.md 40,50; p stories/cooking/public-access.md 55,70; grep -rniE "settings|switches" $R/recipe-basics $R/importing product/cooking/public-access product/cooking/households product/accounts | cut -c1-260
````
<details><summary>result, 23696 chars</summary>

````
=== product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md 254,266
In edit mode the button shows a pencil and opens a calendar.
Saving sets the household's last made to the end of the chosen day, earlier dates included, without adding a timeline event.
When there is a date, a Clear button removes it, so the button reads 'Never'.

#### Made this stays where comments are off

Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
=== product/cooking/recipes/comments-ratings-sharing/share-links.md 48,58
A revoked link opens nothing.
Links of other groups cannot be read or revoked.

#### Opening a share link shows the recipe

Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.

#### A shared recipe can be downloaded

A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.

=== product/cooking/recipes/comments-ratings-sharing/share-links.md 100,112

### Share link visitor calls

Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.

#### Visitors see commenters

The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenters.

#### Refusals to visitors

An unknown, revoked or expired link answers 404 "Token Not Found" for both the recipe data and the zip.
A link id that is not a UUID answers 422.
=== product/cooking/recipes/comments-ratings-sharing/share-links.md 175,195

The page a share link opens in the browser.

#### A shared link shows the recipe page

The share address shows the recipe page in a bare layout, without needing an account, with the recipe's name as the page title.

#### Invalid link in the browser

If the recipe cannot be loaded because the link is unknown or expired, the app moves on to the home page of the group in the address, without a message of its own.

#### Comments on the shared page

The shared page shows the recipe's comments with authors' names, unless comments are disabled for the recipe or the viewer's household.
=== product/cooking/recipes/recipe-basics/recipe-page.md 46,64
When reading, categories, tags, tools and notes appear only if the recipe has some.
Nutrition and files appear only if the recipe's settings show them.

#### Ticking a tool marks it as owned by the h
... [21196 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie && grep -niE "comment" mealie/db/fixes/fix_migration_data.py mealie/routes/spa/__init__.py mealie/services/migrations/mealie_alpha.py mealie/app.py mealie/schema/static/recipe_keys.py | head -30; grep -niE "\"[^\"]*comment[^\"]*\"\s*:" frontend/app/lang/messages/en-US.json
````
<details><summary>result, 958 chars</summary>

````
mealie/db/fixes/fix_migration_data.py:21:    DELETE_REF_TABLES = ["long_live_tokens", "password_reset_tokens", "recipe_comments", "recipe_timeline_events"]
mealie/routes/spa/__init__.py:80:    `</script>` or open a comment, and JSON parsers still read back the original text.
mealie/services/migrations/mealie_alpha.py:57:        recipe["comments"] = []
mealie/app.py:41:If you have any questions or comments about mealie, please use the discord server to talk to the developers or other
mealie/schema/static/recipe_keys.py:40:comment = "comment"
mealie/schema/static/recipe_keys.py:41:comment_count = "commentCount"
218:    "disable-users-from-commenting-on-recipes": "Disable users from commenting on recipes",
219:    "disable-users-from-commenting-on-recipes-description": "Hides the comment section on the recipe page and disables commenting",
509:    "comment": "Comment",
510:    "comments": "Comments",
515:    "disable-comments": "Disable Comments",
````
</details>

I'm editing the spec now: removing everything about recipe comments and fixing the sentences elsewhere that mention them.


**14. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit_spec.py <<'EOF'
import re, os
def sub(f, old, new, n=1):
    s = open(f).read()
    assert s.count(old) == n, (f, old, s.count(old))
    open(f, "w").write(s.replace(old, new))
def drop(f, title):
    """remove a heading with its body, up to the next heading"""
    s = open(f).read()
    pat = re.compile(r"^(#{2,4}) " + re.escape(title) + r"\n.*?(?=^#{1,4} |\Z)", re.M | re.S)
    s, n = pat.subn("", s)
    assert n == 1, (f, title, n)
    open(f, "w").write(s.rstrip("\n") + "\n")

P = "product/general.md"
sub(P, "\nComments keep their older field user.", "")
sub(P, "leaves their comments, timeline events,", "leaves their timeline events,")
sub(P, "### In several areas\n\n", """### In several areas

#### Recipes have no comments

Nobody can write or read a comment on a recipe, in the app or through the API.
Comments written before are deleted, also those that a restored backup or an imported recipe brings along.
The messages in a recipe's timeline are not comments in this sense and stay.

""")

C = "product/cooking/general.md"
sub(C, "\nComments that stand directly under a recipe are the one exception, they are meant for its readers.", "")

R = "product/cooking/recipes/"
drop(R+"general.md", "Where comments are switched off, nobody writes")
sub(R+"general.md", "### Remarks from the source become notes, not comments", "### Remarks from the source become notes")
sub(R+"general.md", "in the note's title if there is one, and writes no comments.", "in the note's title if there is one.")

S = R+"comments-ratings-sharing/"
os.remove(S+"comments.md")
G = S+"general.md"
sub(G, "# Rules for comments, timeline, ratings and share links", "# Rules for timeline, ratings and share links")
sub(G, "Comments, timeline events, ratings and favourites that", "Timeline events, ratings and favourites that")
sub(G, "### Comments and timeline events are changed only", "### Timeline events are changed only")
sub(G, "A comment or timeline event is changed", "A timeline event is changed")
sub(G, "The calls for comments, timeline events,", "The calls for timeline events,")
sub(G, "A new comment or timeline event is stored", "A new timeline event is stored")
sub(G, "### Comments, ratings and share links notify nobody", "### Ratings and share links notify nobody")
sub(G, "Writing, changing or deleting a comment, rating or", "Rating or")
sub(G, "The text of a comment and the subject", "The subject")
sub(G, "### Paged lists of comments and events", "### Paged list of events")
sub(G, "The group-wide lists of comments and of timeline events return", "The group-wide list of timeline events returns")
sub(G, "Both paged lists accept", "The paged list accepts")
sub(G, "other users' comments and events only", "other users' events only")
sub(G, "answers 404, exactly like one that does not exist, and so does reading such a comment.", "answers 404, exactly like one that does not exist.")
sub(G, "Adding a comment, a timeline event or a share lin
... [4093 more characters]
````
<details><summary>result, 10079 chars</summary>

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
 docs/spec/product/cooking/recipes/general.md       |  10 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../importing/web-pages-and-pasted-input.md        |   2 +-
 .../cooking/recipes/recipe-basics/general.md       |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   6 +-
 docs/spec/product/general.md                       |   9 +-
 docs/spec/stories/cooking/public-access.md         |   2 -
 .../cooking/recipes/comments-ratings-sharing.md    |  18 +--
 docs/spec/technical/queries.md                     |   2 +-
 20 files changed, 51 insertions(+), 231 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:171:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:230:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date wi
... [7579 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie && wc -c docs/spec/product/general.md; ls .github/workflows scripts dev/scripts 2>/dev/null | head -40; grep -rlI "docs/spec" .github scripts dev mise.toml 2>/dev/null; test -e docs/spec/open.md && echo open; git diff --check && git add docs/spec && git commit -q -F - <<'EOF'
docs: remove recipe comments from the spec

The owner decided that nobody can write or read recipe comments any
more and that existing ones are deleted. Timeline messages, including
those of the comment event type, stay.

The switch for disabling comments goes with them, and so does the rule
that nothing can be written on a recipe that has it on.

Code: none (follows)
EOF
git status --short --branch; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 590 chars</summary>

````
16564 docs/spec/product/general.md
.github/workflows:
auto-merge-dependencies.yml
auto-merge-l10n.yml
build-package.yml
codeql.yml
docs.yml
e2e.yml
locale-sync.yml
nightly.yml
partial-trivy-container-scanning.yml
publish.yml
pull-request-lint.yml
pull-requests.yml
release-drafter.yml
release.yml
scheduled-checks.yml
stale.yml
test-backend.yml
test-frontend.yml

dev/scripts:
all_recipes_stress_test.py
## change
 .../cooking/recipes/comments-ratings-sharing.md    |  18 +--
 docs/spec/technical/queries.md                     |   2 +-
 20 files changed, 51 insertions(+), 231 deletions(-)
````
</details>

I've taken recipe comments out of the spec and committed it on this branch with `Code: none (follows)`. No code has changed, and I didn't add any questions to `open.md`.

What to check when you read it, most consequential first:

1. **Recipes have no comments** (new): timeline messages stay, including the "Made this" text that the app calls a comment and the "Comment" event type. If you count those as comments, this needs changing.
2. **Where comments are switched off, nobody writes** (removed, along with the disable-comments settings): it also barred anything else people might write on such a recipe.
3. **Recipes have no comments**: deletion also covers comments arriving later in a restored backup or an imported recipe.
4. **Stories**: I removed the Comments goals and the visitor's wish to read what others said, since visitors can't see the timeline.
5. **Stories**: I kept the newcomer's and meal planner's wishes to see what others said, as timeline messages can still serve them.

Decisions changed: "Additions are looked up across households" no longer mentions comments.

The folder and story file named `comments-ratings-sharing` keep their names, to avoid mixing a move into this change.
