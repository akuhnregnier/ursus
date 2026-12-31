# 0-1 / do


**1. Bash** Show branch state and spec layout
````
git status && git log --oneline | head -15 && cat docs/spec/README.md && ls -R docs/spec
````
<details><summary>result, 9704 chars</summary>

````
On branch change
nothing to commit, working tree clean
b3d0608 Start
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no histor
... [7204 more characters]
````
</details>

**2. Bash** Read product general and public-access specs
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/public-access/*.md
````
<details><summary>result, 2050 chars</summary>

````
<persisted-output>
Output too large (61.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/be8df8f5-2703-49fe-8c0d-3cbf2da189a4/tool-results/bc14b0xxg.txt

Preview (start and end):
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 60.1KB omitted …]
### Public cookbooks and the recipe finder

Besides the recipe list, visitors can open a public cookbook and use the recipe finder and the header search of a public group.

#### A public cookbook page is read-only for visitors

It shows the cookbook's name, description and recipes, with no button to edit it or to download it as PDF.

#### Cookbook buttons depend on group and household

Any member of the group can download a cookbook as PDF, with a message that it is being prepared; the Edit button is shown only to users of the cookbook's household.

#### Cookbook recipes follow the shared sort choice

A cookbook's recipes are sorted with a Sort menu whose choice is remembered in the browser.
Picking a new field starts with names A to Z, shortest total time, or highest and newest first for the others; picking it again reverses it.

#### The search dialog searches public recipes for visitors

The header's search dialog looks up recipes half a second after typing stops and shows at most 20; outside one's own group it searches only the public ones.
Closing it clears the search.

#### The finder has no on-hand options for visitors

Visitors of the recipe finder pick from the group's public foods and tools; the options to include what is on hand are hidden and switched off for them, while the substitution option stays.
</persisted-output>
````
</details>

**3. Bash** Read ratings specs and stories
````
cat product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/{general,ratings-and-favourites,share-links}.md stories/general.md stories/cooking/general.md stories/cooking/public-access.md stories/cooking/recipes/{general,comments-ratings-sharing,recipe-basics,cookbooks-organizers}.md; ls glossary.md 2>/dev/null && cat glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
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

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them o
... [7540 more characters]
````
</details>

**4. Bash** Search spec for ratings and visitors
````
grep -rniE '\brating|\bstars?\b|favou?rite|visitor|popular|anonym|without (an account|signing)|not signed in' --include=*.md . | grep -vE '^\./product/cooking/(public-access|recipes/comments-ratings-sharing/ratings)' 
````
<details><summary>result, 19050 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:69:#### Visitors can read the organizers of a public group
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:140:What the calls that list and open categories, tags and tools return, signed in or as a visitor.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:144:The recipe count of an organizer counts every recipe of the group that carries it, of all households, also for anonymous visitors, whether or not those recipes are public.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:168:#### Visitors open organizers by id only
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:172:#### Visitor category paging links to tags
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:#### Visitors' organizer choices come from the public lists
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:216:For someone not signed in to the group, the names offered and shown in filters are loaded from the group's public lists of categories, tags, tools, foods, labels and households.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:38:#### lastMade and rating in recipe filters depend on who asks
./product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:41:An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:109:#### A rating of 0 counts as none
./product/cooking/recipes/cookbooks-organizers/query-filters.md:111:For a signed-in user, filtering or sorting recipes on rating ignores their own rating when it is 0 and uses the recipe's; a recipe rating of 0 is treated as having no rating.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made 
... [16550 more characters]
````
</details>

**5. Bash** Read technical spec files
````
cat technical/{database,stored-data,queries,code,web-app,sign-in}.md
````
<details><summary>result, 3956 chars</summary>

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
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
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
... [1456 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/general.md
````
<details><summary>result, 6500 chars</summary>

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
... [4000 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md; cat stories/cooking/recipes/comments-ratings-sharing.md
````
<details><summary>result, 10547 chars</summary>

````
# Stars and hearts

## Rules

### Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

### Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
People stop rating when every tap is announced to the household.

### A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
A star rating once lost can't be reconstructed.

### An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
A single five looked like a family favourite.

### Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

### Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

#### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
A rating of 0 counts as no rating.
The API sets no bounds on the number.

#### Rating a recipe

A user sets a rating or the favourite mark of a recipe, named by slug or id.
Whichever of the two the request leaves out stays as it was.
An unknown recipe is answered with 404.

#### Marking and listing favourites

A user adds a recipe to their favourites or removes it, and lists their favourites.
An unknown recipe is answered with 404.

#### Ratings and favourites are one's own

A user reads and sets only their own ratings and favourites.
Naming another user is answered with 403, for admins too.

#### A recipe's rating is the average of its users' ratings

A recipe shows the average of the ratings above 0 that users of all households gave it.
Writing the recipe's rating directly does not change it.

#### Sorting and filtering by rating prefers one's own

When recipes are sorted or filtered by rating, a signed-in user's own rating above 0 coun
... [8047 more characters]
````
</details>

**8. Bash** 
````
cat product/cooking/public-access/general.md product/cooking/public-access/exploring-public-groups.md
````
<details><summary>result, 11111 chars</summary>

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
# Public groups

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

### Explore a public grou
... [8611 more characters]
````
</details>

**9. Bash** 
````
sed -n 1,260p product/cooking/general.md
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

**10. Bash** 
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

**11. Bash** 
````
cat product/cooking/public-access/{group-settings,visitors-in-the-web-app}.md stories/general.md stories/cooking/general.md; ls; wc -c product/cooking/general.md product/cooking/public-access/*.md product/cooking/recipes/comments-ratings-sharing/*.md
````
<details><summary>result, 16867 chars</summary>

````
# Group settings

## Rules

### A group preference that is left out stays

A group preference added from now on keeps its stored value when a change leaves it out.
An older app that did not know a setting silently reset it.

### Storage figures come as bytes and as text

Every storage figure added to the group's pages has an integer field ending in Bytes and a readable one ending in Str, like usedStorageBytes and usedStorageStr.
A readable text alone cannot be added up or compared.

### The group's own pages

What a signed-in member reads and sets about their own group under /api/groups: the group itself, its members and households, its preferences and its storage.

#### A member reads their own group

GET /api/groups/self returns the signed-in user's group with its preferences.

#### Members see who else is in the group

Every signed-in user lists the users of their group, of all its households, and reads one by id or username.
Only ids, username and full name are given.
Anyone else is not found.

#### Members see the households of their group

Every signed-in user lists the households of their group, private ones included, and reads one by slug.
Households of other groups are not among them.

#### Group preferences: read by members, changed by group managers

Every member reads the group's preferences: whether the group is private and whether announcements show.
Only a user who may manage the group changes them; others get 403.
A change replaces both, and one that is left out becomes on, so an omitted privacy setting makes the group private.

#### Members see how much storage the group's recipes use

GET /api/groups/storage gives the size of the stored files of all recipes of the group, of every household, against a total of 500 MB.
The total is only reported: the endpoint limits nothing.

### A member's calls about their group

Parameters, answers and limits of the self-service calls under /api/groups.

#### Group calls need a sign-in

The self-service and household calls under /api/groups answer 401 without a valid sign-in, taken from the Authorization header or the session cookie.

#### The group is never named in the request

Self-service calls always act on the signed-in user's own group; no parameter chooses another one, an administrator's requests included.

#### The own group includes its AI settings

GET /api/groups/self gives id, name, slug, preferences and AI provider settings, to every member; it does not list the group's users or households.
... [14367 more characters]
````
</details>

**12. Bash** 
````
grep -rnE 'updated (and|or) random|rating, total time|total time, updated|read-only-view|visitors-get-a|cannot rate|What a visitor cannot use|#what-a-visitor|#explore-a-public|#only-share-links' . ; sed -n 120,140p product/cooking/recipes/recipe-basics/search-and-suggestions.md; sed -n 268,280p product/cooking/recipes/cookbooks-organizers/query-filters.md; sed -n 1,12p product/cooking/recipes/recipe-basics/recipe-page.md; sed -n 190,210p product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 4589 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/query-filters.md:234:Cookbooks, meal plan rules and recipe filtering offer the same fields: categories, tags, ingredients, food label, tools, households, owners, favorites, rating, total time, last made, date created and date updated.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:257:Add Filter lists categories, tags, ingredients, tools, households, owners, favorites, rating, total time and last made; households only when the group has more than one.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:273:The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
./product/cooking/recipes/recipe-basics/recipe-page.md:7:Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
./product/cooking/recipes/recipe-basics/recipe-page.md:196:#### The average is shown only to those who cannot rate
./product/cooking/recipes/recipe-basics/search-and-suggestions.md:131:The list sorts by name, created (default, newest first), last made, rating, total time, updated or random, with a switch between ascending and descending.
./product/cooking/public-access/visitors-in-the-web-app.md:44:### What a visitor cannot use is left out
./product/cooking/public-access/visitors-in-the-web-app.md:124:It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.

The list updates half a second after the search text, filters or order change.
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

A filt
... [2089 more characters]
````
</details>

**13. Bash** Write visitor stars into spec and check
````
cat > /tmp/edit.py <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old, s.count(old))
    open(f, 'w').write(s.replace(old, new))

C = 'product/cooking/recipes/comments-ratings-sharing/'
R = C + 'ratings-and-favourites.md'
G = C + 'general.md'
VS = 'ratings-and-favourites.md#visitor-stars'
VSR = '../comments-ratings-sharing/ratings-and-favourites.md#visitor-stars'
VSP = '../recipes/comments-ratings-sharing/ratings-and-favourites.md#visitor-stars'

sub(R, '### Ratings and favourites\n', '''### Visitor stars

What people without an account think of a public recipe, kept apart from the [ratings of users](#ratings-and-favourites).

#### Visitors give stars to public recipes

Without signing in, anyone gives a [publicly visible](../../public-access/general.md#public-visibility-what-an-anonymous-visitor-may-see) recipe 1 to 5 whole visitor stars.
On the recipe page they click a star, which is saved at once, and clicking it again takes it back.
The stars there show only what was given from this browser, empty if nothing was, and no average.
The stars on recipe cards stay the rating of users.
A recipe that the visitor may not see answers 404.
A signed-in user gives no visitor stars, also not to recipes of another group.

#### One visitor star per browser and recipe

A browser has at most one visitor star on a recipe, and giving another one replaces it.
Another browser, or one whose stored data was cleared, counts as another visitor.
The stars stay as given when that person later signs in.

#### One network address can add only so many visitor stars

A recipe takes at most 10 new visitor stars a day from one network address; one more is refused with 429, and the page says that it was not saved.
Changing or taking back a visitor star is not limited by this.
Without a limit, one person could make any recipe look popular.

#### Visitor stars never change the rating

Visitor stars count in no [rating of a recipe](#a-recipes-rating-is-the-average-of-its-users-ratings), and sorting or filtering by rating ignores them.
The family trusts its stars to come from people who have eaten at its table.

#### Members see what visitors gave

To members of the group, the recipe page shows the average visitor stars and how many visitors gave them, labelled as from visitors.
A recipe without visitor stars shows nothing about them.
The answers to signed-in members have them as visitorStars, with rating and ratingCount; answers to visitors leave them out.

#### Members sort recipes by visitor stars

The sort menu of recipe lists offers members of the group Visitor stars.
It starts with the recipes that most visitors gave stars, among equally many the higher average first, and recipes without visitor stars last; choosing it again reverses this.
The public lists can't be ordered by it.

#### Visitor stars stay while a recipe is private

When a recipe stops being publicly visible, its visitor stars are kept and members still see them.

### R
... [4553 more characters]
````
<details><summary>result, 1229 chars</summary>

````
 .../public-access/exploring-public-groups.md       |  3 +-
 docs/spec/product/cooking/public-access/general.md |  1 +
 .../public-access/visitors-in-the-web-app.md       | 10 ++---
 .../recipes/comments-ratings-sharing/general.md    | 10 ++---
 .../ratings-and-favourites.md                      | 48 +++++++++++++++++++++-
 .../recipes/cookbooks-organizers/query-filters.md  |  2 +-
 docs/spec/product/cooking/recipes/general.md       |  2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |  5 ++-
 .../recipe-basics/search-and-suggestions.md        |  4 +-
 .../cooking/recipes/comments-ratings-sharing.md    |  2 +
 10 files changed, 69 insertions(+), 18 deletions(-)
8484 product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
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
./AGENTS.md
./.claude/skills/ursus-adopt/SKILL.md
./.claude/skills/ursus-audit/SKILL.md
./.claude/skills/ursus-sync/SKILL.md
./ci/check-spec.sh
````
</details>

Those on-disk changes are my own edits. Next I'll run the spec check and review the diff against the general rules.


**14. Bash** Read spec check script and diff
````
cat ci/check-spec.sh; git diff -U1 | grep -v '^index'
````
<details><summary>result, 19650 chars</summary>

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
... [17150 more characters]
````
</details>

**15. Bash** Fix remaining wording, commit, run spec check
````
cat > /tmp/edit2.py <<'EOF'
def sub(f, old, new):
    s = open(f).read()
    assert s.count(old) == 1, (f, old, s.count(old))
    open(f, 'w').write(s.replace(old, new))
C = 'docs/spec/product/cooking/recipes/'
P = C + 'recipe-basics/recipe-page.md'
sub(P, '### Visitors get a read-only view', '### Visitors can\'t change a recipe')
sub(P, '#### The average is shown only to those who cannot rate', '#### The average is shown only where stars can\'t be clicked')
sub(P, 'Where a user can rate, the stars show their own rating and never the group\'s average.', 'Where someone can click the stars, they show what that person gave and never an average of others.')
sub(P, 'The average is only a fallback for when the reader cannot be offered a rating of their own.', 'The average is only a fallback for when the reader cannot be offered stars of their own.')
sub(C + 'comments-ratings-sharing/general.md', '### Only share links and media work without signing in', '### Without signing in there are share links, media and visitor stars')
EOF
python3 -I /tmp/edit2.py && git commit -qam "docs(spec): let visitors give stars to public recipes

Visitor stars are kept apart from users' ratings, because the stars
are to speak only for people who have eaten at the family's table.

Code: none (follows)
````
<details><summary>result, 259 chars</summary>

````
2f744cc docs(spec): let visitors give stars to public recipes
b3d0608 Start
🔍 15 Total (in 4ms) 🔗 6 Unique ✅ 13 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 82 files
Summary: 0 issues in 0 files
exit 0
````
</details>

I've written visitor stars into the spec and committed it with `Code: none (follows)`. The spec check passes.

Your request runs against an existing goal: "I want the stars to speak only for people who have eaten at our table". To keep both, visitor stars are counted separately from members' ratings.

What the spec now says beyond your request (most are in `ratings-and-favourites.md`):

1. **Visitor stars never change the rating:** nor do they affect sorting or filtering by rating. There is also no switch to turn them off, so every public recipe accepts them.
2. **One network address can add only so many visitor stars:** 10 new ones per recipe per day. The number is my own pick; one visitor star per browser alone is easy to get around.
3. **Visitors give stars to public recipes:** on the recipe page they now see only their own stars, no longer the family's average, which stays on recipe cards.
4. **Members see what visitors gave:** average and count, on the recipe page. Visitors don't see these.
5. **Members sort recipes by visitor stars:** "popular" means most visitors first, then the higher average, so many low ratings outrank a few high ones.
6. **Visitors give stars to public recipes:** signed-in users of other groups can't give them.
7. **Visitor stars stay while a recipe is private:** members still see them.

No decisions under `technical/` changed.
