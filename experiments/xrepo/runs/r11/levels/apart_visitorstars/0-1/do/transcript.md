# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
4308a57 Start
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In 
... [3435 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; cat product/general*.md technical/general*.md stories/general*.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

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
  
... [7540 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/cooking/recipes/comments-ratings-sharing/{general,ratings-and-favourites}.md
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

**4. Bash** 
````
cat product/cooking/public-access/{general,visitors-in-the-web-app,exploring-public-groups}.md
````
<details><summary>result, 20842 chars</summary>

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
# Visitors in the web app

## Rules

### Last made is not offered as a sort to visitors

For visitors the sort menus have no Last made entry.
A remembered choice of sorting by last made is replaced by sorting by creation date while they browse.

### Member pages send visitors to sign in and back

Opening a page that needs an account while signed out leads to the login page, which after signing in returns to the address that was asked for.

### Viewing choices are remembered in the browser

Sort order, the compact card view and the last recipe search are stored in the browser, not in the account, so they also apply to visitors and do not f
... [18342 more characters]
````
</details>

**5. Bash** 
````
cat stories/cooking/recipes/comments-ratings-sharing.md stories/cooking/public-access.md stories/general.md stories/cooking/general.md; cat technical/*.md
````
<details><summary>result, 15584 chars</summary>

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

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have si
... [13084 more characters]
````
</details>

**6. Bash** 
````
head -c 12000 product/general.md
````
<details><summary>result, 11999 chars</summary>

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
... [9499 more characters]
````
</details>

**7. Bash** 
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

**8. Bash** 
````
grep -rniE "rating|rated|favou?rite|\bstar|popular|without (an account|signing)|visitor.*(change|write)|read.only|rate limit" product stories technical | grep -v "comments-ratings-sharing/ratings-and" | cut -c1-260
````
<details><summary>result, 2081 chars</summary>

````
<persisted-output>
Output too large (47.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/44e49db3-07fc-4b5b-af84-124c93f79e2e/tool-results/bh4i1u51e.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:10:### A new kind of organizer can be merged from the start
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:182:The Cookbooks page and the category, tag and tool pages open only for a signed-in member of the group in the address; anyone else is sent to the start page.
[… 45.7KB omitted …]
stories/accounts/users.md:37:As somebody who already had an account before the household switched to a shared login I want to arrive at that same account, so that my recipes and favourites are still mine.
stories/accounts/users.md:65:As a friend who has heard about the product from a host I want to start a space of my own where newcomers are welcome, so that my family's meals are kept apart from theirs.
stories/accounts/users.md:73:As somebody not at ease with computers I want to be told what is wrong with my sign-up while keeping what I have typed, so that I can finish it without starting over.
stories/accounts/administration.md:17:As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
stories/accounts/administration.md:47:As an administrator I want to give a relative who struggles with sign-up forms a ready account, so that they can simply start using it.
technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/code.md:5:### Generated types and exports follow the schemas
technical/code.md:7:After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/shelfie && cat > /tmp/edit.py <<'EOF'
from pathlib import Path
R = Path("docs/spec/product/cooking/recipes/comments-ratings-sharing")
P = Path("docs/spec/product/cooking/public-access")
S = Path("docs/spec/stories/cooking/recipes/comments-ratings-sharing.md")

def sub(path, old, new):
    t = path.read_text()
    assert t.count(old) == 1, (path, old, t.count(old))
    path.write_text(t.replace(old, new))

rf = R / "ratings-and-favourites.md"
new = """### Visitor stars

What people without an account think of a public recipe, to show what is popular.

#### Visitors give stars to public recipes

Without signing in, anyone can give a publicly visible recipe one to five whole stars.
Any other recipe is answered with 404, and another value with 422.
A signed-in user of another group can do the same, and the stars are not tied to their account.

#### Visitor stars are kept apart from the rating

Visitor stars never count towards a recipe's rating, and do not change sorting or filtering by rating.
A recipe shows their average and, as ratingCount, how many were given.
Both are shown on the recipe page to members and visitors alike, labelled as coming from visitors.
They are kept while a recipe is not public and count again when it is.

#### One visitor rating per browser and recipe

A visitor clicks a star on the recipe page and it is saved at once.
The same browser shows the choice again; another star replaces it and the same star takes it back.
Nobody is asked for a name or any other detail.
Members of the group are not offered visitor stars, they rate the recipe itself.
Without accounts one person can count more than once, for instance with a second browser.

#### Visitor stars are limited per network address

One network address can give, change or take back visitor stars 30 times an hour.
More is answered with 429 and a sentence saying to try again later.

Why: Without sign-in, a script could otherwise make any recipe look popular.

#### Sorting by visitor stars

Members of the group can sort the recipe page by visitor stars: most ratings first, then the higher average.
Recipes without any come last; choosing it again reverses the order.
Visitors are not offered this sort.

"""
sub(rf, "### Favourites in the app\n", new + "### Favourites in the app\n")

g = R / "general.md"
sub(g, "### Only share links and media work without signing in\n", "### Little works without signing in\n")
sub(g, "require a signed-in user.\n", "require a signed-in user; visitor stars do not.\n")
sub(g, "or a publicly visible recipe.\n", "or a publicly visible recipe, and adds only visitor stars.\n")
sub(g, "The app offers the heart, clickable stars, the timeline", "The app offers the heart, clickable stars for the recipe's rating, the timeline")
sub(g, "other than through a share link.\n", "other than through a share link or by giving visitor stars.\n")
sub(g, "comments, timeline events, everyone's ratings and favourites of it and all its share links.", "comments, ti
... [1501 more characters]
````
<details><summary>result, 7216 chars</summary>

````
 .../public-access/exploring-public-groups.md       |  3 +-
 .../public-access/visitors-in-the-web-app.md       |  5 +--
 .../recipes/comments-ratings-sharing/general.md    | 14 ++++----
 .../ratings-and-favourites.md                      | 38 ++++++++++++++++++++++
 .../cooking/recipes/comments-ratings-sharing.md    |  4 +++
 5 files changed, 54 insertions(+), 10 deletions(-)
 4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
 6621 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 7764 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
 7609 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
37266 total
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:41:Its media address serves it without signing in.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:162:It requires signing in as a member of that group.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:201:The edit dialog changes subject and message and can upload, crop or remove the image; the event's date cannot be changed.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:57:A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:87:#### Links cannot be changed
docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md:103:Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:21:Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:120:#### Stars on recipe cards are read-only
docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:141:Without signing in, anyone can give a publicly visible recipe one to five whole stars.
docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md:12:### Little works without signing in
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:5:### Visitors get a read-only vi
... [4716 more characters]
````
</details>

**10. Bash** 
````
G=docs/spec/product/cooking/recipes/comments-ratings-sharing && sed -n 1,30p docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md; python3 -I - <<'EOF'
from pathlib import Path
R = Path("docs/spec/product/cooking/recipes/comments-ratings-sharing")
for f, old, new in [
  ("general.md", "### Little works without signing in\n", "### Only share links, media and visitor stars work without signing in\n"),
  ("ratings-and-favourites.md", "A recipe shows their average and, as ratingCount, how many were given.\n", "A recipe shows their average and, as ratingCount, how many were given, counted by browser since people can't be told apart.\n"),
]:
    p = R / f; t = p.read_text(); assert t.count(old) == 1; p.write_text(t.replace(old, new))
EOF
git diff
````
<details><summary>result, 10663 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Rules

### Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

### Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

### Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

### Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

### The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
index 7bd466d..1d16a80 100644
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -15,7 +15,8 @@ Why: They are shared by all households of a group, so household privacy does not
 
 ### Explore a public group
 
-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
+Addresses under /api/explore/groups/{group} that need no sign-in.
+They only read, except for giving visitor stars.
 
 #### A private or unknown group cannot be explored
 
diff --git a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
index f004c0c..76bfa2e 100644
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
@@ -44,7 +44,8 @@ The choices in a visitor's filters for categories, tags, tools, foods, labels an
 ### What a visitor cannot use is left out
 
 Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of 
... [8163 more characters]
````
</details>

One more sentence still says visitors can't rate. I'll fix it, search for any others, and commit.


**11. Bash** 
````
python3 -I - <<'EOF'
from pathlib import Path
p = Path("docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md"); t = p.read_text()
old = "owner or card menus, and cannot rate.\n"
assert t.count(old) == 1
p.write_text(t.replace(old, "owner or card menus, and cannot change the recipe's rating.\nThey can give visitor stars to a public recipe.\n"))
EOF
grep -rniE "cannot rate|can't rate|read-only (view|address)|visitors (cannot|can't)|nothing (can be )?change" docs/spec/product docs/spec/stories | cut -c1-200
git add docs/spec && git commit -q -F - <<'EOF'
docs(spec): add visitor stars for public recipes

A person without an account can give stars to a public recipe.
The spec keeps these stars apart from the rating that members give.
A goal says that the rating shows only the opinion of people who ate the dish.

Code: none (follows)
EOF
git status --short; git log --stat -1 | cat
````
<details><summary>result, 1645 chars</summary>

````
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:5:### Visitors get a read-only view
docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md:197:#### The average is shown only to those who cannot rate
docs/spec/product/cooking/meal-plan/entries-and-copies.md:73:The ids must be exactly the entries now in those lists, otherwise 409 and nothing changes.
docs/spec/product/cooking/public-access/exploring-public-groups.md:40:#### Visitors cannot sort or filter by when a recipe was last made
docs/spec/product/accounts/administration/managing-users-and-households.md:54:When administrators edit their own account and change whether they are an administrator, the answer is 403 and nothing cha
commit c225007dd6ac78cb74a4571ae1832fb50dcf0854
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:37:25 2026 +0000

    docs(spec): add visitor stars for public recipes
    
    A person without an account can give stars to a public recipe.
    The spec keeps these stars apart from the rating that members give.
    A goal says that the rating shows only the opinion of people who ate the dish.
    
    Code: none (follows)

 .../public-access/exploring-public-groups.md       |  3 +-
 .../public-access/visitors-in-the-web-app.md       |  5 +--
 .../recipes/comments-ratings-sharing/general.md    | 14 ++++----
 .../ratings-and-favourites.md                      | 38 ++++++++++++++++++++++
 .../cooking/recipes/recipe-basics/recipe-page.md   |  3 +-
 .../cooking/recipes/comments-ratings-sharing.md    |  4 +++
 6 files changed, 56 insertions(+), 11 deletions(-)
````
</details>

**12. Bash** 
````
sed -n 190,206p docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
````
<details><summary>result, 698 chars</summary>

````
The recipe page's menu lists the group's custom actions, applied with the current scale.
A post action reports that the message was sent or that something went wrong.

### Rating and recording cooking

The stars, the Last Made button and the I Made This dialog.

#### The average is shown only to those who cannot rate

Where a user can rate, the stars show their own rating and never the group's average.

Why: The average is only a fallback for when the reader cannot be offered a rating of their own.

#### Rating with stars

Members rate in whole stars, and clicking the current rating again removes it.
They see their own rating, empty if they have none; visitors see the average, with halves.
````
</details>

I wrote visitor stars into the spec and committed it on this branch with `Code: none (follows)`. No code changed. This is what now stands there beyond your request, most consequential first:

1. **Visitor stars are kept apart from the rating:** they never change a recipe's rating, sorting or filtering by rating, because a goal says stars speak only for people who ate at your table.
2. **Visitors give stars to public recipes:** means 1 to 5 stars, not a single "like"; signed-in people from other groups can give them too. There is no off switch, so recipes already public accept them after the update.
3. **One visitor rating per browser and recipe:** it can be changed or taken back and needs no name, but one person can count twice with a second browser.
4. **Visitor stars are limited per network address:** 30 actions an hour, a number I chose; guests on one Wi-Fi share it.
5. **Sorting by visitor stars:** only members get it; the most ratings come first, then the higher average.
6. **Visitor stars are kept apart from the rating:** visitors also see the average and count; they survive a recipe going private and coming back.
7. **A copy starts without history**, **Deleting a recipe removes its additions:** a copy gets no visitor stars, and deleting a recipe deletes them.
8. I also added two goals and adjusted older sentences that said visitors can't rate or that public addresses only read.

No decisions changed.

I didn't add an `open.md`, since nothing blocks the work. If you want visitors' stars to count in the recipe's own rating instead, item 1 and the goal about "people who have eaten at our table" both need to change.
