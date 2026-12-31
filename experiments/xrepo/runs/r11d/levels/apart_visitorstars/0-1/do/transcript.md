# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7301 chars</summary>

````
On branch change
nothing to commit, working tree clean
4b75bf6 Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && cat stories/*.md product/general*.md technical/general*.md glossary.md 2>/dev/null; grep -rn '^##' --include=*.md product technical
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (215.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d944529-08ff-4c58-aaad-ee6aa8078293/tool-results/b5d2kwfzo.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
ls -R . ; cat stories/*.md | head -c 28000
````
<details><summary>result, 2976 chars</summary>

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

./product/cooking/recipes/cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./product/cooking/recipes/importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

./product/cooking/shopping-lists:
general.md
lists-and-items.md
recipes-on-lists.md
web-app-pages.md

./stories:
accounts
cooking
general.md

./stories/accounts:
administration.md
general.md
users.md

./stories/cooking:
foods-units-labels.md
general.md
households.md
meal-plan.md
public-access.md
recipes
shopping-lists.md

./stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md

./technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that lo
... [476 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general*.md cooking/general*.md cooking/recipes/general*.md
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d944529-08ff-4c58-aaad-ee6aa8078293/tool-results/bbg65mqap.txt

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

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat comments-ratings-sharing/general.md comments-ratings-sharing/ratings-and-favourites.md
````
<details><summary>result, 12509 chars</summary>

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
... [10009 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && cat glossary.md; ls technical; cat technical/general*.md; grep -rniE 'without an account|without signing in|signed[- ]out|not signed in|anonymous|visitor|public (recipe|group|household|page|view|explore|cookbook)|explore|rating|star|rate.?limit|popular|cookie' . --include=*.md | grep -v 'ratings-and-favourites' | cut -c1-260
````
<details><summary>result, 1969 chars</summary>

````
<persisted-output>
Output too large (68KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d944529-08ff-4c58-aaad-ee6aa8078293/tool-results/bxfqq3r27.txt

Preview (first 2KB):
cat: glossary.md: No such file or directory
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
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:10:### A new kind of organizer can be merged from the start
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:69:#### Visitors can read the organizers of a public group
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:71:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:140:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:144:The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:168:#### Visitors open organizers by id only
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:172:#### Visitor category paging links to tags
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:182:The Cookbooks page and the category, tag and tool pages open only for a signed-in member of the group in the address; anyone else is sent to the start page.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:#### Visitors' organizer choices come from the public lists
...
</persisted-output>
````
</details>

**7. Bash** 
````
cat product/general.md | head -c 29000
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

**8. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md | tail -c +29000; cat cooking/general.md cooking/recipes/general.md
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

**9. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/public-access && cat general.md group-settings.md exploring-public-groups.md
````
<details><summary>result, 16330 chars</summary>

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
# Group settings

## Rules

### A group preference that is left out stays

A group preference added from now on keeps its stored value when a change leaves it out.
An older app that did not know a setting silently reset it.

### Storage figures come as bytes and as text

Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
A readable text alone cannot be added up or compared.

### The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its p
... [13830 more characters]
````
</details>

**10. Bash** 
````
cat visitors-in-the-web-app.md shared-recipes-and-media.md
````
<details><summary>result, 19102 chars</summary>

````
# Visitors in the web app

## Rules

### Last made is not offered as a sort to visitors

For visitors the sort menus have no Last made entry.
A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.

### Member pages send visitors to sign in and back

Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.

### Viewing choices are remembered in the browser

Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not follow a user to another device.

### Organizing pages of a group are for its members

The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.

### More recipes load on scrolling

Recipe lists first load up to 64 recipes and then 32 more each time the end is reached.
Coming back to a list restores the scroll position.

### Recipes without a total time sort last

When sorted by total time, recipes that have none come at the end in either direction.

### Random opens one of the listed recipes

The Random button above a recipe list opens one recipe picked from those matching the current search and filters.
It is disabled while the list is empty.

### An unexplorable group leads to the login page

If the public recipe list answers 404, as for a private or unknown group, the web app goes to the login page instead of showing an empty list.

### Visitors filter with the group's public lists

The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.

### What a visitor cannot use is left out

Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
The star rating is the exception: it stays visible but cannot be changed.

Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.

### The web app shows visitors no members

Visitors get no recipe owner on a recipe page and no filters by owner or by who favorited a recipe.

Why: Users are private: group members are not visible outside the group, so there is no public list of them to show or filter by.

### Finding
... [16602 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/stories && cat cooking/general.md cooking/public-access.md cooking/recipes/*.md accounts/*.md
````
<details><summary>result, 2175 chars</summary>

````
<persisted-output>
Output too large (34.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/6d944529-08ff-4c58-aaad-ee6aa8078293/tool-results/b3pieh42k.txt

Preview (first 2KB):
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: public access

## Goals

### All of it

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

### Public groups

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

...
</persisted-output>
````
</details>

**12. Bash** 
````
cat cooking/meal-plan.md cooking/shopping-lists.md cooking/households.md cooking/foods-units-labels.md; cd ../technical; cat code.md database.md stored-data.md web-app.md; grep -nE '^##|proxy|client address|IP' sign-in.md queries.md translations.md
````
<details><summary>result, 17644 chars</summary>

````
# Stories: meal plan

## Goals

### All of it

As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.

As a teenager I want to look up what we are eating and put forward what I'd like, so that I have a say in our meals and aren't surprised at the table.

As a parent I want to decide meals ahead and still change them when life gets in the way, so that the question of dinner doesn't start from nothing every evening.

### Meal plan entries

As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.

As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.

As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.

As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.

As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.

As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.

### Plan feed and history

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

### Planner pages

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forge
... [15144 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec/stories && sed -n '/### Public groups/,$p' cooking/public-access.md; cat cooking/recipes/comments-ratings-sharing.md
````
<details><summary>result, 8534 chars</summary>

````
### Public groups

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

### Group settings

As the person who looks after our family's group I want one switch that closes everything to outsiders, so that I can be sure of our privacy without checking every recipe.

As a parent who closed the group for a while I want what we had chosen to share to come back when we open it again, so that I don't have to set it all up a second time.

As somebody new to the family's group I want to see who else is in it and which households there are, so that I know whose cooking I am looking at.

As an ordinary member I want to know that only those trusted with the group can change what it shows to the world, so that nobody opens our kitchen on a whim.

As an administrator of a small home server I want to find out how much room our recipes take up, so that I can act before the disk fills.

As a grandparent who finds announcements distracting I want our group to be able to switch them off for everyone, so that the family sees its recipes and not news about the software.

### Shared recipes and media

As a cook I want to send one recipe to a friend who has no account, so that they can make it without seeing the rest of our collection.

As somebody who shows our dishes to friends I want a picture to show what really came out of our kitchen, so that nobody feels cheated at the table.

As somebody who shared a family secret for a dinner party I want the access to run out or be taken back, so that it doesn't stay open for good.


... [6034 more characters]
````
</details>

**14. Bash** 
````
cat cooking/recipes/general.md cooking/recipes/cookbooks-organizers.md cooking/recipes/importing.md cooking/recipes/recipe-basics.md
````
<details><summary>result, 14248 chars</summary>

````
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
# Stories: cookbooks organizers

## Goals

### All of it

As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.

As somebody new to the household I want to browse the collection by the kinds of dishes it holds, so that I learn what is cooked here without knowing any recipe by name.

As a parent I want the way we group recipes to keep up as the collection grows and changes, so that tidying it never becomes a chore of its own.

As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.

### Organizers: categories, tags and tools

As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.

As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.

As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.

As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.

As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.

As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.

### Cookbooks of a household

As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.

As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their
... [11748 more characters]
````
</details>

**15. Bash** 
````
cat accounts/*.md
````
<details><summary>result, 11214 chars</summary>

````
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

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to see what takes up room and clear out left
... [8714 more characters]
````
</details>

**16. Bash** 
````
cd /work/shelfie; grep -rniE 'favou?rite|rating' docs/spec/product --include=*.md | grep -v 'comments-ratings-sharing/' | cut -c1-220; ls mealie/db/models/users mealie/routes/explore; grep -rniE 'rate.?limit|x-forwarded|client\.host' mealie --include=*.py | head
````
<details><summary>result, 8651 chars</summary>

````
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:38:#### lastMade and rating in recipe filters depend on who asks
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, els
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:109:#### A rating of 0 counts as none
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:111:For a signed-in user, filtering or sorting recipes on rating ignores their own rating when it is 0 and uses the recipe's; a recipe rating of 0 i
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; ratin
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rati
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:197:#### A rating of zero cannot be filtered for
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:199:A rating row left at or set to 0 counts as not filled in, so the filter is not complete.
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, fav
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:239:Someone who is not signed in to the group gets no Owners and no Favorites field, and no list of users is loaded for them.
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:273:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or a
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:7:Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
docs/spec/produ
... [6151 more characters]
````
</details>

I've read the spec and every goal. Next I'm checking the contribution rules and links, then writing the change so visitor stars stay apart from the family's own rating.


**17. Bash** 
````
cd /work/shelfie; sed -n '/Writing Style/,+30p' CONTRIBUTING.md; grep -rn 'only-share-links\|what-a-visitor-cannot\|personal-and-social\|explore-a-public' docs/spec; ls .github/workflows dev/scripts 2>/dev/null | grep -i spec; grep -rl 'docs/spec' .github dev 2>/dev/null; grep -n -B2 -A5 'Own rating first\|#### Rating with stars\|cannot rate' docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 3363 chars</summary>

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

5-### Visitors get a read-only view
6-
7:Someone who is not a member of the group sees recipes without editing, favourites, timeline, la
... [863 more characters]
````
</details>

**18. Bash** 
````
cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    p = "docs/spec/" + path
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (path, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))

R = "product/cooking/recipes/comments-ratings-sharing/"
P = "product/cooking/public-access/"
LINK = "ratings-and-favourites.md#visitor-stars"

sub(R + "ratings-and-favourites.md", "### Stars in the app\n", """### Visitor stars

What people without an account think of a public recipe, so that the group sees what is popular.

#### Visitors give stars to public recipes

Somebody who is not signed in gives a publicly visible recipe 1 to 5 whole stars, changes them or takes them back.
No account, name or other detail is asked for, and no text can be added.
A recipe that is not publicly visible is answered with 404.

#### Visitor stars are kept apart from the members' rating

Visitor stars never change a recipe's rating, what sorting and filtering by rating give, or what meal plan rules pick.

Why: The rating speaks for the people of the group, and anybody on the internet can give visitor stars.

#### One visitor rating per browser and recipe

A browser has at most one visitor rating for a recipe, and giving stars again replaces it.
The browser remembers it, so it is shown again on the next visit.
Another browser, or the same one after its data is cleared, counts as another visitor.

#### New visitor ratings are limited per network address

One network address adds at most 30 new visitor ratings within 24 hours, over all recipes and groups; further ones are refused with 429 and a sentence in detail.message.
Changing or taking back a rating does not count.
The limit slows down somebody who wants to push a recipe up, it does not make that impossible.

#### Nothing about the visitor is kept

A visitor rating is stored with a random identifier of the browser, and with no name or network address.

#### Members see what visitors gave

On the recipe page, members of the group see the average of its visitor stars with one decimal place and how many visitors gave them, as visitorRating and visitorRatingCount in the API.
A recipe without visitor stars shows neither.

#### Members sort by what is popular with visitors

The sort menu of the recipe page offers members of the group Popular with Visitors: the most visitor ratings first, among equal numbers the higher average first, and recipes without any last.
Choosing it again reverses the order.

#### Visitors are not told what others gave

No answer without sign-in contains the average or number of visitor stars, and a public list that sorts or filters by them answers 400.

#### Visitor stars stay with a recipe that is made private

While a recipe is not publicly visible, its visitor stars cannot be given or changed, and members still see them.
They count again when it is public again.
Deleting the recipe deletes them, and a copy of a recipe starts without any.

### Stars in the app
""")

g 
... [3877 more characters]
````
<details><summary>result, 15980 chars</summary>

````
 .../public-access/exploring-public-groups.md       |  2 +-
 docs/spec/product/cooking/public-access/general.md |  2 +-
 .../public-access/visitors-in-the-web-app.md       |  8 +++-
 .../recipes/comments-ratings-sharing/general.md    | 10 ++---
 .../ratings-and-favourites.md                      | 52 ++++++++++++++++++++++
 .../cooking/recipes/recipe-basics/recipe-page.md   |  5 ++-
 .../cooking/recipes/comments-ratings-sharing.md    |  2 +
 7 files changed, 71 insertions(+), 10 deletions(-)
 4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
 6777 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 8545 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
 7609 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
10339 docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
48542 total
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:12:A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to t
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:61:When the AI-assisted import names categories, tags or tools, each is matched against the group's existing ones, allow
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:41:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's hou
docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md:235:A page leaves a field out only where it already covers it in a way that would conflict.
docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md:162:The editor has a name, a description, the filter builder and a Public Cookbook switch, with a help note that public cookbooks ca
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:41:Its media address serves it without signing in.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:29:Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:57:A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
docs/spec/
... [13480 more characters]
````
</details>

**19. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && sed -n 118,135p public-access/visitors-in-the-web-app.md; sed -n 122,140p recipes/recipe-basics/search-and-suggestions.md; sed -n 262,280p recipes/cookbooks-organizers/query-filters.md
````
<details><summary>result, 2770 chars</summary>

````
Addresses with the older separate parameters for categories, tags, tools, foods and households, including their require-all switches, are turned into the current filter form when opened.

#### Newest recipes first by default

The recipe page sorts by creation date, newest first, until something else is chosen.
It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.

#### Reset clears search, filters and sort

The Reset button empties the search and the filters and returns the sort to newest first.

#### Clicking a tag on a card filters by it

Clicking an organizer on a recipe card sets it as the filter for its kind, replacing an earlier choice of that kind.
If the current filter is an advanced one, the clicked organizer replaces the whole filter.

#### Visitors are still offered a Last made filter
Search text and filter are put into the address, so it can be shared; the order is not.

#### The last search comes back

Opening the recipe list without parameters restores the last search and filter.
Reset clears them and returns to newest first.

#### Sort choices

The list sorts by name, created (default, newest first), last made, rating, total time, updated or random, with a switch between ascending and descending.
Visitors are not offered last made, and a remembered last made order falls back to created for them.

#### Recipes without a total time go last

Sorting by total time puts recipes without one at the end in both directions.
Other orders put empty values first when ascending and last when descending.

#### More recipes load while scrolling

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

#### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

#### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, fil
... [270 more characters]
````
</details>

**20. Bash** 
````
cd /work/shelfie && cat > /tmp/edit2.py <<'EOF'
def sub(path, old, new):
    p = "docs/spec/product/cooking/" + path
    s = open(p, encoding="utf-8").read()
    assert s.count(old) == 1, (path, old)
    open(p, "w", encoding="utf-8").write(s.replace(old, new))

L = "ratings-and-favourites.md#visitor-stars"
F = "comments-ratings-sharing/ratings-and-favourites.md#visitor-stars"
V = "public-access/visitors-in-the-web-app.md"
sub(V, "rating, total time, updated and random; the direction",
    f"rating, total time, updated, random and [Popular with Visitors](../recipes/{F}) (members only); the direction")
sub("recipes/recipe-basics/search-and-suggestions.md",
    "The list sorts by name, created (default, newest first), last made, rating, total time, updated or random, with a switch between ascending and descending.",
    f"The list sorts by name, created (default, newest first), last made, rating, total time, updated, random or, for members, [Popular with Visitors](../{F}), with a switch between ascending and descending.")
R = "recipes/comments-ratings-sharing/ratings-and-favourites.md"
sub(R, "Choosing it again reverses the order.\n\n#### Visitors are not told",
    "Choosing it again reverses the order.\nWhere it is not offered, a remembered choice of it is replaced by sorting by creation date.\n\n#### Visitors are not told")
sub(V, "Clicking the value that is already theirs takes it back.\n",
    "Clicking the value that is already theirs takes it back.\nRecipe cards show visitors the average as before.\n")
sub("recipes/recipe-basics/recipe-page.md", "### Visitors get a read-only view", "### Visitors cannot change a recipe")
EOF
python3 -I /tmp/edit2.py && git diff && grep -rn 'visitors-get-a-read-only' docs/spec
````
<details><summary>result, 13829 chars</summary>

````
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
index 7bd466d..7fd8ef1 100644
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -15,7 +15,7 @@ Why: They are shared by all households of a group, so household privacy does not
 
 ### Explore a public group
 
-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
+Addresses under /api/explore/groups/{group} that need no sign-in and only read, except for [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
 
 #### A private or unknown group cannot be explored
 
diff --git a/docs/spec/product/cooking/public-access/general.md b/docs/spec/product/cooking/public-access/general.md
index b69c0cf..199ac54 100644
--- a/docs/spec/product/cooking/public-access/general.md
+++ b/docs/spec/product/cooking/public-access/general.md
@@ -1,6 +1,6 @@
 # Rules for public access and the group's pages
 
-What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.
+What can be reached without signing in (the public explore pages, shared recipes, link previews, media files and [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars)), and what a member reads and sets about their own group.
 
 ## Rules
 
diff --git a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
index f004c0c..1a1e19f 100644
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
@@ -44,7 +44,7 @@ The choices in a visitor's filters for categories, tags, tools, foods, labels an
 ### What a visitor cannot use is left out
 
 Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
-The star rating is the exception: it stays visible but cannot be changed.
+Stars are the exception: those on recipe cards are visible but cannot be changed, and on the recipe page a visitor who is not signed in gives [visitor stars](../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars).
 
 Why: A recipe 
... [11329 more characters]
````
</details>

**21. Bash** 
````
cd /work/shelfie && f=docs/spec/product/cooking/public-access/visitors-in-the-web-app.md && python3 -I - "$f" <<'EOF'
import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
old="Recipe cards show visitors the average as before.\nA signed-in member of another group gets no such stars and sees the recipe's average as before."
assert s.count(old)==1
open(p,"w",encoding="utf-8").write(s.replace(old,"Recipe cards show visitors the recipe's average.\nA signed-in member of another group gets no such stars and sees the recipe's average."))
EOF
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify visitor stars for public recipes

Visitors without an account can give stars to public recipes.
The spec keeps these stars apart from the rating of the recipe.
Members of the group see them and can sort by them.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 68 chars</summary>

````
f20089d docs: specify visitor stars for public recipes
4b75bf6 Start
````
</details>

I wrote visitor stars into the spec and committed it on this branch with `Code: none (follows)`. No code changed, and I didn't add an `open.md`.

**Check this first:** the request goes against one existing goal: "I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers." Visitors can only leave a number of stars, with no text or name, but that is still something left by strangers.

What the spec now says that you didn't ask for:
1. **Visitor stars are kept apart from the members' rating:** they never change a recipe's rating, rating sort or filter, or meal plan picks.
2. **Visitors give stars to public recipes:** 1 to 5 whole stars, with no on/off switch, so recipes that are already public accept them as soon as this ships.
3. **The stars of a visitor are their own:** on the recipe page, signed-out visitors no longer see the family's average, only their own stars; recipe cards still show the average.
4. **New visitor ratings are limited per network address:** 30 in 24 hours; the number is my proposal.
5. **One visitor rating per browser and recipe:** clearing browser data allows another vote, so popularity can be inflated.
6. **Members see what visitors gave / Visitors are not told what others gave:** only the group sees the average and count.
7. **Members sort by what is popular with visitors:** the most ratings come first, then the higher average.
8. **Visitor stars:** signed-in members of other groups aren't offered them, and a recipe made private keeps the ones it has.

No decisions changed.
