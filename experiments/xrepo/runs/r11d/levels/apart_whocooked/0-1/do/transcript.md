# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7301 chars</summary>

````
On branch change
nothing to commit, working tree clean
9d10fd2 Start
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
... [4801 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && ls -a . && cat stories/* && cat product/general*.md technical/general*.md; cat glossary.md
````
<details><summary>result (error), 5270 chars</summary>

````
Exit code 1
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
  5659 ./product/cooking/shopping-lists/recipes-on-lists.md
 14517 ./product/cooking/shopping-lists/lists-and-items.md
  2718 ./product/cooking/shopping-lists/general.md
  8441 ./product/cooking/meal-plan/feed-webhooks-and-history.md
  4660 ./product/cooking/meal-plan/random-meals-and-rules.md
  4646 ./product/cooking/meal-plan/general.md
  9459 ./product/cooking/meal-plan/entries-and-copies.md
 12278 ./product/cooking/meal-plan/planner-pages.md
 11615 ./product/cooking/general.md
  
... [2770 more characters]
````
</details>

**3. Bash** 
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

**4. Bash** 
````
cat product/cooking/general.md product/cooking/recipes/general.md
````
<details><summary>result, 14447 chars</summary>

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
... [11947 more characters]
````
</details>

**5. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/general.md product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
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
cat technical/*.md; cat stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/comments-ratings-sharing.md
````
<details><summary>result, 11219 chars</summary>

````
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to the addresses that were checked.

Why: Resolving a second time could let a host switch to an internal address after it passed the check.
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor'
... [8719 more characters]
````
</details>

**7. Bash** 
````
cat stories/accounts/*.md stories/cooking/{households,meal-plan,public-access,foods-units-labels,shopping-lists}.md
````
<details><summary>result, 2147 chars</summary>

````
<persisted-output>
Output too large (29.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/d318e68f-4072-44e8-957c-3d62ee987484/tool-results/b1z15gysz.txt

Preview (first 2KB):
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

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

...
</persisted-output>
````
</details>

**8. Bash** 
````
cat stories/cooking/recipes/{recipe-basics,importing,cookbooks-organizers}.md
````
<details><summary>result, 13582 chars</summary>

````
# Stories: recipe basics

## Goals

### All of it

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

### Pictures, files and exports

As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.

As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.

As a granddaughter I want the crooked photo of my grandfather at the stove to stay on his recipe, so that I see him whenever I cook it.

As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.

As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.

As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.

As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.

### Viewing, editing and cooking from a recipe

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.

As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.

As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.

As a parent, I want to note that we made a dish and how it went, so that next time I reme
... [11082 more characters]
````
</details>

**9. Bash** 
````
grep -rniE "timeline|last made|made (this|it)|cooked|I made" product --include=*.md | grep -v "timeline-and-last-made.md" | cut -c1-400
````
<details><summary>result, 16793 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a number from 0 to 5.
product/cooking/recipes/cookbooks-organizers/query-filters.md:222:#### Visitors are not offered sorting by last made
product/cooking/recipes/cookbooks-organizers/query-filters.md:224:Outside their own group people see no Last Made entry in the sort menus of recipe lists.
product/cooking/recipes/cookbooks-organizers/query-filters.md:225:A remembered Last Made sort is replaced there by date created.
product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
product/cooking/recipes/cookbooks-organizers/query-filters.md:273:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:37:It belongs to the household that made it, within its group; its slug is unique within the group.
product/cooking/recipes/cookbooks-organizers/general.md:11:People looked for Äpfel after Zucchini and made it a second time.
product/cooking/recipes/comments-ratings-sharing/comments.md:84:#### Comments do not appear in the timeline by themselves
product/cooking/recipes/comments-rating
... [14293 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat recipes/recipe-basics/general.md; sed -n 1,30p recipes/recipe-basics/recipe-page.md; sed -n 185,250p recipes/recipe-basics/recipe-page.md; cat meal-plan/general.md; sed -n 20,50p meal-plan/feed-webhooks-and-history.md;  sed -n 130,160p meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 13966 chars</summary>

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
... [11466 more characters]
````
</details>

**11. Bash** 
````
cat public-access/general.md households/general.md; sed -n 1,40p public-access/shared-recipes-and-media.md; grep -rniE "privateHousehold|private household|lockEdit|showRecipeTimeline|recipePublic|full name" . | cut -c1-300 | head -40; cat ../../../../mealie/db/models/recipe/recipe_timeline.py; grep -rn "made_this\|made this\|madeThis\|made-this" ../../../../mealie --include=*.py --include=*.json | grep -v "lang/messages/[a-df-z]" | head
````
<details><summary>result, 11364 chars</summary>

````
# Rules for public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.

## Rules

### What a visitor may not see looks as if it did not exist

Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.

### Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

### New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
Families who opened their recipes to friends did not expect to find them in a search engine.

### Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
People switched something to private and others still saw the stored copy.

### Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
Pages without a group in their address count every signed-in user as being in their own group.

### Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
Nothing of a private group is publicly visible.
In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
# Rules for all of households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

## Rules

### Pages for managing the household redirect

The household settings, webhooks and notifiers pages send a member without the permission to manage the household to the home page.

### The profile offers only what one may do

The profile page leaves out, rather than disables, what the member may not do: the household settings, webhook and notifier cards without the permission to manage the household, the members card without manage, and the invitation button without invite.

### Hous
... [8864 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && grep -rn "private_household" mealie --include=*.py | grep -v alembic | head -30; grep -n "rivate" docs/spec/product/cooking/households/preferences-and-profile.md docs/spec/product/accounts/administration/managing-users-and-households.md
````
<details><summary>result, 4253 chars</summary>

````
mealie/routes/app/app_about.py:35:        if default_household and default_household.preferences and not default_household.preferences.private_household:
mealie/routes/_base/base_controllers.py:103:        if not household or household.preferences.private_household:
mealie/schema/household/household_preferences.py:12:    private_household: bool = True
mealie/db/models/household/preferences.py:26:    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
mealie/repos/public_visibility.py:22:    return Household.preferences.has(HouseholdPreferencesModel.private_household.is_(False))
mealie/repos/public_visibility.py:41:    return bool(household and household.preferences and not household.preferences.private_household)
mealie/services/household_services/household_service.py:45:                    private_household=group.preferences.private_group,
mealie/services/group_services/group_service.py:46:                private_household=group_preferences.private_group,
mealie/services/user_services/registration_service.py:70:            private_household=self.registration.private,
docs/spec/product/cooking/households/preferences-and-profile.md:8:A household became private again because an app didn't send the field.
docs/spec/product/cooking/households/preferences-and-profile.md:34:A household created without preferences is private, and its recipes are not public, when its group is private.
docs/spec/product/cooking/households/preferences-and-profile.md:35:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
docs/spec/product/cooking/households/preferences-and-profile.md:37:#### A private household is not shown to the public
docs/spec/product/cooking/households/preferences-and-profile.md:39:Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
docs/spec/product/cooking/households/preferences-and-profile.md:76:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
docs/spec/product/cooking/households/preferences-and-profile.md:77:An empty body therefore makes the household private.
docs/spec/product/cooking/households/preferences-and-profile.md:124:####
... [1753 more characters]
````
</details>

I'm writing the spec entry now. One existing rule, about private households, collides with "everybody in the group", so I'll raise that for the owner.


**13. Bash** 
````
python3 - <<'E'
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md'
s=open(p).read()
new='''### Who has cooked a recipe

#### The recipe page lists who cooked it and when

Each line has the full name of the person and the day, the newest day first, and every recorded cooking can be reached.
Where there is none, the page says that nobody has recorded cooking it yet.

#### Everybody in the group sees the list

Members of all households of the group see it, except for [what a private household cooked](../../general.md#a-private-household-keeps-its-things-from-the-other-households), which only its own members see.
Visitors, members of other groups and whoever opens a share link don't see it.

#### What counts as cooked

A cooking is what [Made this](#what-made-this-records) records, for [linked recipes](#including-linked-recipes) too, and what [the meal plan enters in the history](../../meal-plan/feed-webhooks-and-history.md#planned-recipes-enter-the-recipe-history), under the name of the entry's user.
Other timeline events don't count, nor does setting or correcting the last made date, which names nobody.
Cookings recorded before the list existed appear too, but one whose subject somebody has rewritten may be missing.
Deleting the timeline event of a cooking takes it off the list.

#### A household is listed once a day

[No day after today is listed](../../general.md#planned-is-not-yet-cooked), and a household appears at most once for a day.
If several of its members recorded the same day, the one who recorded it first is named.

'''
m='### Made this and last made\n'
assert s.count(m)==1
open(p,'w').write(s.replace(m,new+m))
open('docs/spec/open.md','w').write('''# Open questions

## Everybody in the group sees the list

The request: everybody in the group sees who cooked a recipe.
[A private household keeps its things from the other households](product/cooking/general.md#a-private-household-keeps-its-things-from-the-other-households), and households of a private group start as private.
The entry follows that rule for now. The timeline today shows the whole group these cookings, private households' too.

- Keep it so: in many families each household may see only its own cooks in the list.
- Make the list an exception: everybody in the group sees the cooks of private households too.
''')
E
git diff --stat; wc -c docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; grep -rn "open.md\|spec" .github/workflows 2>/dev/null | head; grep -rn "user-made-this" frontend/app --include=*.vue | head -3
git add docs/spec && git commit -q -F - <<'E'
docs(spec): list who has cooked a recipe and when

Adds the owner's request to the spec, on the recipe page, for the group.

Open in docs/spec/open.md: whether cookings of private households are
shown to the other households.

The request also goes against a goal in the stories: relatives'
households should not learn how seldom somebody makes their di
... [136 more characters]
````
<details><summary>result, 683 chars</summary>

````
 .../timeline-and-last-made.md                      | 24 ++++++++++++++++++++++
 1 file changed, 24 insertions(+)
12041 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
.github/workflows/codeql.yml:54:        # If you wish to specify custom queries, you can do so here or in a config file.
.github/workflows/codeql.yml:55:        # By default, queries listed here will override any specified in a config file.
frontend/app/components/Domain/Recipe/RecipeLastMade.vue:322:  newTimelineEvent.value.subject = i18n.t("recipe.user-made-this", { user: auth.user.value?.fullName });
eee99e3 docs(spec): list who has cooked a recipe and when
9d10fd2 Start
````
</details>

I added the list to the spec as "Who has cooked a recipe" in `timeline-and-last-made.md` and committed it with `Code: none (follows)`.

**Please decide before the code follows** (`docs/spec/open.md`, which keeps CI red until you answer it and it's deleted): should everybody also see cooks from private households? I kept the existing privacy rule, so they don't. Households in a private group start as private, so many families would only see their own household's cooks.

**It goes against one goal:** "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes". The new list shows this on the recipe itself. The timeline already shows these cookings to the whole group.

What the spec now says beyond your request:
1. **Everybody in the group sees the list:** private households' cooks are hidden from other households, and visitors and share links see none.
2. **What counts as cooked:** meals from the plan count automatically, even if nobody confirmed cooking them.
3. **What counts as cooked:** setting the last made date by hand, or adding other timeline events, doesn't count.
4. **A household is listed once a day:** if two members record the same day, only the first is named.
5. **What counts as cooked:** past cookings appear too, though ones with a rewritten subject may be missing.
6. **What counts as cooked:** deleting a cooking's timeline event removes it from the list.

No decisions changed.
