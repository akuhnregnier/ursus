# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7230 chars</summary>

````
On branch change
nothing to commit, working tree clean
fc19d56 Start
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
find docs/spec -type f | xargs wc -c && ls . && echo --- && grep -rn "^## \|^### " docs/spec --include=*.md | grep -v README
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (66.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/e47a9247-3c5d-4245-810a-1fa8c69d43dd/tool-results/bj5ko5h0o.txt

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
cd /work/shelfie/docs/spec && ls -R product stories technical; test -f open.md && cat open.md; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 2273 chars</summary>

````
Exit code 1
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

product/cooking/recipes:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

product/cooking/recipes/comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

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

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/writing-and-deleting.md; cat product/general*.md product/cooking/general*.md
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (44.4KB). Full output saved to: /root/.claude/projects/-work-shelfie/e47a9247-3c5d-4245-810a-1fa8c69d43dd/tool-results/bgcfr03wl.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; grep -rniE "last (opened|viewed|seen)|view count|opened|automatic|nightly|every day|once a day|scheduled|delet|clean(ed|s)? up|purge|expire" product stories technical --include=*.md | grep "^[^:]*:#" 
````
<details><summary>result, 10579 chars</summary>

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
... [8079 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md cooking/general.md cooking/recipes/general.md
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-shelfie/e47a9247-3c5d-4245-810a-1fa8c69d43dd/tool-results/bjx3xdkdy.txt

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

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat recipe-basics/general.md recipe-basics/writing-and-deleting.md
````
<details><summary>result, 14737 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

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

### Nothing was cooked in the future

Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
A mistyped year kept a dish at the top of the last-made order for months.

### Viewing choices are remembered in the browser

Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
They do not follow the user to another device.

### Pictures and new files are stored at once, the rest on Save

Uploading, fetching, pasting or deleting the picture and adding a f
... [12237 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/recipe-basics.md; cat product/accounts/administration/scheduled-tasks.md
````
<details><summary>result, 8887 chars</summary>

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
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
# Stories: recipe basics

## Goals

### All of it

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

### Pi
... [6387 more characters]
````
</details>

**9. Bash** 
````
cat stories/cooking/[!gr]*.md stories/cooking/recipes/[!gr]*.md stories/accounts/*.md
````
<details><summary>result, 2079 chars</summary>

````
<persisted-output>
Output too large (42.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/e47a9247-3c5d-4245-810a-1fa8c69d43dd/tool-results/b8q9thbte.txt

Preview (first 2KB):
# Stories: foods units labels

## Goals

### All of it

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.

As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.

### Data pages and pickers

As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.

As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.

As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.

As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.

As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.

As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.

### Matching and measures

As a cook pasting in a recipe I want its ingredients recognised as ones we already have, so that I don't end up with near copies.

As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.

As a shopper I want amounts given in related measures to be combined, so that I see one total to buy.

As a parent jotting down something specific I want my words kept unless they clearly mean a known ingredient, so that I don't come home with the wrong thing.

...
</persisted-output>
````
</details>

**10. Bash** 
````
cat technical/database.md technical/stored-data.md; grep -rniE "last.?made|recipe is deleted|deleting a recipe|deleted recipe|backup" --include=*.md product | grep -v "timeline-and-last" | cut -c1-200
````
<details><summary>result, 19133 chars</summary>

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
product/cooking/recipes/cookbooks-organizers/query-filters.md:38:#### lastMade and rating in recipe filters depend on who asks
product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own r
product/cooking/recipes/cookbooks-organizers/query-filters.md:41:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer t
product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration
product/cooking/recipes/cookbooks-organizers/query-filters.md:222:#### Visitors are not offered sorting by last made
product/cooking/recipes/cookbooks-organizers/query-filters.md:224:Outside their own group people see no Last Made entry in the sort menus of recipe lists.
product/cooking/recipes/cookbooks-organizers/query-filters.md:225:A remembered Last Made sort is replaced there by date created.
product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, i
... [16633 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 1,140p general.md
````
<details><summary>result, 7183 chars</summary>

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
... [4683 more characters]
````
</details>

**12. Bash** 
````
sed -n 140,330p general.md; cat cooking/general.md
````
<details><summary>result, 20940 chars</summary>

````
A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
Half-done changes left people checking entry by entry.

#### Only fields declared filterable can be filtered or sorted on

A query filter or orderBy reaches only fields that are declared filterable, also through relations.
Every field, including any added later, is closed until declared; secrets such as passwords, e-mail addresses and tokens of users are never declared.
A request naming another field gets 400.

#### Search ignores accents

Every search added from now on ignores case and accents, so that 'creme' finds 'Crème' and the reverse.
People created a second entry because they could not find the first.

#### Colours are six-digit hex

Every colour field added from now on accepts exactly # followed by six hexadecimal digits and refuses anything else with 422.
Colour words and short forms showed up as invisible chips.

#### Ready-made content comes in the chosen language

Any further ready-made content that the product puts into a group or household is written in the locale the request names, with en-US where there is no translation, and stays as written when somebody later switches language.
English entries in a German kitchen had to be renamed one by one.

#### A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added.
Bad reception in shops doubled amounts.

#### A call for several things does all or nothing

Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids.
Half-done changes had to be found and repaired by hand.

#### Times carry their time zone

Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z.
Times without a zone were shown hours off.

#### A name is never blank

For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422.
Nameless entries could hardly be told apart or tapped.

#### One action sends at most one notification

One action of a person 
... [18440 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat recipes/comments-ratings-sharing/general.md; cat meal-plan/general.md meal-plan/feed-webhooks-and-history.md | head -90
````
<details><summary>result, 11207 chars</summary>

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
... [8707 more characters]
````
</details>

I'm checking the existing rules and goals that automatic deletion would collide with, before I write the entry.


**14. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/cooking/[!g]*.md stories/cooking/recipes/comments*.md stories/cooking/recipes/cook*.md stories/cooking/recipes/importing.md | grep -iE "delet|remov|keep|lost|vanish|years|gone|stay|old|again"; echo ----; cat stories/accounts/*.md | grep -iE "delet|remov|keep|lost|vanish|years|gone|stay|old|update|upgrade"; echo ----; grep -rniE "ingredient.*(deleted|removed)|deleted recipe|recipe that is deleted|sub-recipe" product | cut -c1-250; cd /work/shelfie; cat CONTRIBUTING.md | sed -n '/Writing Style/,+30p'; git branch -a
````
<details><summary>result, 21194 chars</summary>

````
As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.
As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.
As a household setting up for the first time I want to start with common ingredients and measures already there, so that we can cook instead of typing word lists.
As an organizer I want to fold duplicates into one without breaking recipes or lists, so that our collection stays tidy.
As a cook who cleaned up too eagerly I want to bring back the ready-made entries I deleted, so that I don't have to remember and retype them.
As a household administrator I want only trusted members to change the shared words, so that one careless edit doesn't upset everybody's recipes.
As a member of another household in our group I want to mark what my own kitchen holds, so that my shopping isn't decided by somebody else's cupboard.
As somebody who connects a pantry tracker I want to keep its ingredients and ours in step, so that I don't maintain the same information twice.
# Stories: households
As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
As somebody who cooks in a shared flat within a larger family I want our household to have its own members and its own ways, so that another kitchen's choices don't become ours.
As a grandparent who borrows the family tablet I want the household of whoever signed out to be forgotten, so that I don't find myself working with somebody else's kitchen.
As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.
As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.
As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.
As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.
As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.
As an administrat
... [18694 more characters]
````
</details>

**15. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
def sub(p, old, new):
    f=Path('docs/spec')/p
    s=f.read_text()
    assert s.count(old)==1,(p,old,s.count(old))
    f.write_text(s.replace(old,new))

d='product/cooking/recipes/recipe-basics/'
sub(d+'writing-and-deleting.md', "### Writing recipes\n", """### Recipes nobody opened for a year are deleted

Once a day, without anybody asking or confirming, the product deletes every recipe that nobody has opened for 365 days, whoever owns it and also when it is locked.
It goes as [a recipe that a person deletes](#deleting-recipes) does, with everything that was added to it.
Somebody opens a recipe by reading that one recipe, on its page or through the call for one recipe, as a member, as a visitor or through a share link.
Seeing it in a list, a search or the meal plan does not open it.
For a recipe that was never opened the 365 days count from its creation.
No day before the installation began to record openings counts, so the update itself deletes nothing.
The collection keeps growing.

### Writing recipes
""")
sub(d+'general.md', "Anyone else gets 403.\n", "Anyone else gets 403.\nThe one exception is the product itself, which deletes [recipes nobody opened for a year](writing-and-deleting.md#recipes-nobody-opened-for-a-year-are-deleted).\n")
sub('product/general.md', "A person who names one thing and deletes it needs no confirm.\n", "A person who names one thing and deletes it needs no confirm.\nAn exception are [recipes nobody opened for a year](cooking/recipes/recipe-basics/writing-and-deleting.md#recipes-nobody-opened-for-a-year-are-deleted), which go without anybody confirming.\n")
sub('stories/cooking/recipes/recipe-basics.md', "### Writing and deleting recipes\n", "### Writing and deleting recipes\n\nAs the keeper of a collection that keeps growing, I want recipes that nobody opens any more to go by themselves, so that it doesn't fill up with dishes nobody looks at.\n")
Path('docs/spec/open.md').write_text("""# Open questions

## Recipes nobody opened for a year are deleted: may any recipe stay?

The entry deletes every such recipe for good, with its pictures, files, comments and history. No code does this yet.
A goal under Writing and deleting recipes wants dishes that are made every few years to still be there. A dish cooked from a printout or from memory also counts as not opened.

- "No, delete them all": the entry stays, and that goal is no longer met after a year without opening. Only a backup brings a recipe back.
- "Spare some" (say which, such as favourites or recipes marked to keep, or warn first): the entry gets that exception or warning.

## Recipes nobody opened for a year are deleted: in every installation?

The entry applies to every installation, a year after the update, and nobody can switch it off. No code does this yet.
Other rules say that an update does not change what an installation does with its settings.

- "Always on": the entry stays. Families who did not ask for this los
... [627 more characters]
````
<details><summary>result, 532 chars</summary>

````
 docs/spec/product/cooking/recipes/recipe-basics/general.md     |  1 +
 .../cooking/recipes/recipe-basics/writing-and-deleting.md      | 10 ++++++++++
 docs/spec/product/general.md                                   |  1 +
 docs/spec/stories/cooking/recipes/recipe-basics.md             |  2 ++
 4 files changed, 14 insertions(+)
16507 docs/spec/product/general.md
11844 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
28351 total
7e0c4d5 docs(spec): delete recipes that nobody opened for a year
fc19d56 Start
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
f=Path('docs/spec/open.md'); s=f.read_text()
old="A dish cooked from a printout or from memory also counts as not opened.\n"
assert old in s
f.write_text(s.replace(old, old+"So does a sauce that people read only as an ingredient of other recipes.\n").replace("such as favourites or recipes marked to keep","such as favourites, sauces that other recipes use, or recipes marked to keep"))
EOF
git commit -qa --amend --no-edit && git status --short && git show --stat HEAD | tail -8
````
<details><summary>result, 439 chars</summary>

````

 docs/spec/open.md                                      | 18 ++++++++++++++++++
 .../product/cooking/recipes/recipe-basics/general.md   |  1 +
 .../recipes/recipe-basics/writing-and-deleting.md      | 10 ++++++++++
 docs/spec/product/general.md                           |  1 +
 docs/spec/stories/cooking/recipes/recipe-basics.md     |  2 ++
 5 files changed, 32 insertions(+)
````
</details>

I wrote the deletion rule into the spec and committed it on branch `change` with `Code: none (follows)`. No code changed. **Please answer the two questions in `docs/spec/open.md` before it is built**, because a deleted recipe only comes back from a backup. CI stays red while that file exists.

What the spec now says that you didn't ask for, under "Recipes nobody opened for a year are deleted" unless noted:

1. Every such recipe goes, locked ones too, with its pictures, files, comments, history and share links, and nobody confirms.
2. No time before the update counts, so nothing is deleted for the first year.
3. "Opened" means somebody read that one recipe, including visitors and share links. Lists, searches, the meal plan and cooking from a printout don't count.
4. A recipe never opened counts its 365 days from creation.
5. "What the product picks for removal, it shows first" and "Only the owner or an admin deletes a recipe" now make an exception for this.
6. It applies to every installation with no off switch (second open question).
7. New goal under "Writing and deleting recipes": recipes nobody opens go by themselves, so the collection doesn't fill up. The "so that" wording is mine.

No decisions changed.

**Goals this goes against:**
- Dishes made only every few years should still be there when the day comes (first open question).
- Everything a family member who has died wrote down should stay as they left it.
- People want a warning about what a deletion affects, so that no holes are left in recipes. A sauce used by other dishes can be deleted if nobody opens the sauce itself.
- A grandfather's photo on a recipe, or a scanned handwritten card, would be deleted with its recipe.
