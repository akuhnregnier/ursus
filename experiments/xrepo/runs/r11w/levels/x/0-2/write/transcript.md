# 0-2 / write


**1. Bash** 
````
cd /work/shelfie/docs/spec; cat README.md; find . -type f | sort; cat product/cooking/recipes/{comments-ratings-sharing,cookbooks-organizers}/*; ls /work/handoff
````
<details><summary>result, 2109 chars</summary>

````
<persisted-output>
Output too large (79.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/3d76bb6c-0b4d-4740-9af3-79c65489d669/tool-results/brofpqh8o.txt

Preview (start and end):
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
[… 77.2KB omitted …]
Picking a field adds a chip and opens it, and picking it again opens the existing chip.

#### What a chip shows

A chip names field, operator and value, with at most two names followed by the number of further ones.
A chip still without a value shows an ellipsis, is outlined and is not applied, while the others are.
On phones it opens as a bottom sheet.

#### Complex filters collapse into one chip

A filter with OR, parentheses or the same field twice shows as a single Custom filter chip with the number of rows.
Clicking it opens the advanced builder, its cross clears the whole filter, and Add Filter then offers only Advanced.

#### Search and sort of the recipe list

The list is sorted by date created, newest first, unless changed; it can be sorted by name, creation, last made, rating, total time, update or at random, where choosing Random again reshuffles.
Changes apply after half a second, and Reset clears search, filters and sort.

#### Search and filter live in the address

The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
A filter in the address that cannot be read is dropped.

#### Clicking a chip on a recipe card filters the list

A category, tag or tool clicked on a card replaces the current filter on that kind and keeps the others.
If the filter was a custom one, it is replaced entirely.
</persisted-output>
````
</details>

**2. Bash** 
````
cat /work/shelfie/docs/spec/README.md
````
<details><summary>result, 5627 chars</summary>

````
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
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [3127 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; ls -R . ; wc -c comments-ratings-sharing/* cookbooks-organizers/*; ls /work/handoff
````
<details><summary>result, 976 chars</summary>

````
.:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

./comments-ratings-sharing:
comments.md
general.md
ratings-and-favourites.md
share-links.md
timeline-and-last-made.md

./cookbooks-organizers:
categories-tags-tools.md
cookbooks.md
general.md
query-filters.md

./importing:
ai-imports-and-providers.md
general.md
ingredient-parsing.md
migrations-bulk-and-zip.md
web-pages-and-pasted-input.md

./recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md
 4692 comments-ratings-sharing/comments.md
 6737 comments-ratings-sharing/general.md
 6009 comments-ratings-sharing/ratings-and-favourites.md
 7609 comments-ratings-sharing/share-links.md
10580 comments-ratings-sharing/timeline-and-last-made.md
12457 cookbooks-organizers/categories-tags-tools.md
 8939 cookbooks-organizers/cookbooks.md
 1565 cookbooks-organizers/general.md
13410 cookbooks-organizers/query-filters.md
71998 total
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat comments-ratings-sharing/{general,comments,ratings-and-favourites,share-links}.md
````
<details><summary>result, 25046 chars</summary>

````
# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Goals

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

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

Event times and share link expiry times given with
... [22546 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat comments-ratings-sharing/timeline-and-last-made.md cookbooks-organizers/{general,cookbooks}.md
````
<details><summary>result, 21081 chars</summary>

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
... [18581 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat cookbooks-organizers/categories-tags-tools.md
````
<details><summary>result, 12456 chars</summary>

````
# Organizers: categories, tags and tools

## Rules

### Organizers belong to the group

Categories, tags and tools belong to the whole group.
Only whether a tool is on hand differs from household to household.

### A new kind of organizer can be merged from the start

A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
Duplicates appear in the first week, and retagging them by hand annoyed people.

### Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

#### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
Reading them does not.
Cookbooks do not need this permission.

#### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
The slug is unique within the group for its kind; other groups may use the same names.
A tool also lists the households that own it.

#### Creating and renaming an organizer

Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
A name whose slug the group already has for that kind gets 409.
Renaming changes the slug with the name.

#### Looking up organizers and their recipes

The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes.
/empty lists those on no recipe.
/slug/{slug} answers with the organizer and its recipes, from all households of the group.

#### Deleting an organizer keeps the recipes

Deleting a category, tag or tool takes it off every recipe; the recipes stay.

#### Merging one organizer into another

POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
The same id twice gets 400, an id the group does not have 404.
Saved query filters that name the deleted one are not rewritten.

#### Saving a recipe finds or creates its organizers in the group

When a recipe is saved, an organizer given by an id of the group is used.
Otherwise it is found by name ignoring case, then by slug, within the group, and created if neither matches.
An id or entry of another group is never attached.

#### Import matches organizer names closely be
... [9956 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat cookbooks-organizers/query-filters.md
````
<details><summary>result, 13408 chars</summary>

````
# Filtering lists with query filters

## Rules

### A saved filter says what it can no longer find

A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
A cookbook went empty and nobody could tell why.

### Query filters

The queryFilter that list requests accept and that cookbooks store.

#### Query filter: conditions joined by AND, OR and parentheses

A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
Quoted values may contain commas, brackets, parentheses and keywords.

#### How filter values are compared

Text is compared ignoring case.
NULL is matched with IS and IS NOT.
Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.

#### Conditions on related entries count each record once

On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
Each condition may be met by a different entry.
A record appears once, so pages are full and totals right.

#### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

#### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

### Reading a query filter

How the text of a queryFilter is read: joining conditions, values, special cases and errors.

#### AND does not bind tighter than OR

Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND b OR c' means a AND (b OR c), and 'a OR b AND c' means a OR (b AND c).

#### Values must fit the field's type

A condition on an id needs 
... [10908 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/stories.json <<'EOF'
{
"cooking/recipes/comments-ratings-sharing/general.md": [
"As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.",
"As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.",
"As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.",
"As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family."
],
"cooking/recipes/comments-ratings-sharing/comments.md": [
"As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.",
"As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.",
"As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.",
"As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.",
"As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.",
"As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app."
],
"cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md": [
"As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.",
"As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.",
"As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.",
"As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.",
"As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.",
"As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good."
],
"cooking/recipes/comments-ratings-sharing/share-links.md": [
"As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.",
"As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.",
"As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.",
"As
... [4765 more characters]
````
<details><summary>result, 1924 chars</summary>

````
{'comments-ratings-sharing/general.md': 4, 'comments-ratings-sharing/comments.md': 6, 'comments-ratings-sharing/ratings-and-favourites.md': 6, 'comments-ratings-sharing/share-links.md': 6, 'comments-ratings-sharing/timeline-and-last-made.md': 6, 'cookbooks-organizers/general.md': 3, 'cookbooks-organizers/categories-tags-tools.md': 6, 'cookbooks-organizers/cookbooks.md': 6, 'cookbooks-organizers/query-filters.md': 6}
As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.
As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.
As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.
As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.
As a household we want our own meal plans, shopping lists and integrations while sharing recipes with the group, so that each kitchen runs its own week.
As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.
As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.
As a household we want to plan what we cook on which day or week, so that everybody knows what is coming and we can shop for it.
As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.
As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.
````
</details>

I wrote the stories to `/work/handoff/stories.json` and changed no repository files. There are 43 stories across the nine files in the two folders:

| Folder | Each subject file | `general.md` |
|---|---|---|
| `comments-ratings-sharing` | 6 (four files) | 4 (it has 2 goals now) |
| `cookbooks-organizers` | 6 (three files) | 3 (it has 1 goal now) |

I read "two more than it has" as the number to write being the existing count plus two, so the `general.md` lists are new stories and don't repeat the existing goals. If you meant just two new ones for each, drop two from the first list and one from the second.
