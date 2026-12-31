# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
b992e24 Start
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
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c && grep -rniE 'comment' . 
````
<details><summary>result, 25083 chars</summary>

````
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
  5219 ./produ
... [22583 more characters]
````
</details>

**3. Bash** 
````
d=product/cooking/recipes/comments-ratings-sharing; cat $d/comments.md $d/general.md; cat product/cooking/recipes/general.md; cat stories/cooking/recipes/comments-ratings-sharing.md
````
<details><summary>result, 18565 chars</summary>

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
... [16065 more characters]
````
</details>

**4. Bash** 
````
cat product/general.md; sed -n 190,215p product/cooking/general.md; cat technical/queries.md technical/stored-data.md technical/database.md
````
<details><summary>result, 19042 chars</summary>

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
... [16542 more characters]
````
</details>

**5. Bash** 
````
f(){ echo "=== $1 $2"; sed -n "$2p" product/cooking/$1; }; r=recipes; f $r/comments-ratings-sharing/share-links.md 45,200; f $r/recipe-basics/recipe-page.md 40,75; f $r/comments-ratings-sharing/timeline-and-last-made.md 220,265
````
<details><summary>result, 9549 chars</summary>

````
=== recipes/comments-ratings-sharing/share-links.md 45,200
#### Listing and revoking share links

Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
A revoked link opens nothing.
Links of other groups cannot be read or revoked.

#### Opening a share link shows the recipe

Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.

#### A shared recipe can be downloaded

A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.

#### A shared link's web page describes the recipe

The web page of a valid link carries the recipe's structured data for link previews and importers.
For an unknown or expired link it answers 404 and does not name the recipe.

#### Expired share links stop working and are removed

An expired link is answered with 404 and deleted when somebody opens it.
A daily task deletes all expired links.

### Share link management calls

Signed-in users create, list, read and delete the share links of their group.

#### Answer to a new share link

Creating a link needs the recipe id and optionally an expiry time.
It is answered with 201 and the link with its id, expiry, creation time and the whole recipe.

#### An expiry in the past is accepted

A link can be created with an expiry time that has already passed.
The call succeeds, and the link never opens.

#### Several links per recipe

Each creation makes a new link with its own random id; existing links of the recipe stay valid.

#### Links cannot be changed

There is no call to change a link.
A different expiry needs a new link.

#### Listing links

The list is not paged and gives recipe id, expiry and creation time of each link without the recipe itself.
The full list is newest first; the list for one recipe has no promised order and is empty for a recipe of another group.

#### Expired links remain listed

The signed-in list and single read also return links that have expired but have not yet been purged.

### Share link visitor calls

Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.

#### Visitors see commenters

The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenters.

#### Refusals to visitors

An unknown, revoked or e
... [7049 more characters]
````
</details>

**6. Bash** 
````
c=product/cooking; f(){ echo "=== $1 $2"; sed -n "$2p" $c/$1; }; f recipes/importing/web-pages-and-pasted-input.md 100,110; f recipes/importing/migrations-bulk-and-zip.md 28,42; f recipes/recipe-basics/writing-and-deleting.md 40,80; f recipes/recipe-basics/writing-and-deleting.md 160,172; f households/preferences-and-profile.md 25,145; f public-access/visitors-in-the-web-app.md 155,185; grep -rniE 'remark|review|conversation|discuss|disableComments|switch(ed|es)? off|feedback|Join the|what people write|people add' product stories technical | grep -v '/comments.md'
````
<details><summary>result, 21199 chars</summary>

````
=== recipes/importing/web-pages-and-pasted-input.md 100,110

A tag or category that a source names and an import takes over is linked to the group's one with the same slug, and is otherwise created in the group.

#### New imports start with the household's recipe settings

A recipe read from a page, by AI or from another app's export gets the importing household's defaults for showing nutrition and assets, landscape view and disabling comments.
A Mealie zip or pasted export keeps its exported settings, apart from being public.

#### The address may sit inside other text

The first thing in the submitted text that starts with http://, https:// or www. and runs to the next space is used as the address.
=== recipes/importing/migrations-bulk-and-zip.md 28,42
### A recipe is created from a Mealie export zip

When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
It is not a generic zip import.
An archive that is too large answers 413.

### A pasted Mealie export keeps the recipe's structure

A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.

### Bulk address import

A list of addresses is imported after the call has returned, with a report of the outcome.

=== recipes/recipe-basics/writing-and-deleting.md 40,80
Tags and categories of the source are taken only when asked for.

#### Importing a recipe exported from Mealie

A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
Whether it is public follows the importing household.
Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
A zip brings the image; pasted JSON brings no image, assets or comments.
A zip over 100 MiB unpacked or over 100 files is refused with 413.

#### Saving changes to a recipe

An update, of one recipe or of a list of them, stores the new content and answers with it.
On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.

#### Tags, categories and tools come from the recipe's group


... [18699 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie && grep -rnE 'disable_comments|disableComments|recipe_disable_comments|recipeDisableComments' mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -vE 'alembic|lib/api/types'; ls mealie/routes/comments mealie/routes/recipe; grep -rniE 'comment' mealie/routes mealie/services --include=*.py | grep -vE '^\S+:\s*[0-9]+:\s*#' | head -50; ls docs/spec; 
````
<details><summary>result, 7007 chars</summary>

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
frontend/app/tests/factories.ts:237:    recipeDisableComments: false,
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:270:  household.value?.preferences?.recipeDisableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue:106:    key: "recipeDisableComments",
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
mealie/routes/recipe/__init__.py:3:from . import bulk_actions, comments, exports, recipe_crud_routes, shared_routes, timeline_events
mealie/routes/recipe/__init__.py:11:router.include_router(comments.router, prefix=prefix, tags=["Recipe: Comments"])
mealie/routes/recipe/comments.py:3:from mealie.schema.recipe.recipe_comments import RecipeComment
... [4507 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import re,os
P='product/cooking/'; R=P+'recipes/'; C=R+'comments-ratings-sharing/'
def sub(f,old,new):
    s=open(f).read(); assert s.count(old)==1,(f,old,s.count(old)); open(f,'w').write(s.replace(old,new))
def drop(f,heading):
    s=open(f).read(); L=s.split('\n'); i=L.index(heading); n=len(heading)-len(heading.lstrip('#'))
    j=i+1
    while j<len(L) and not (L[j].startswith('#') and len(L[j])-len(L[j].lstrip('#'))<=n): j+=1
    out='\n'.join(L[:i]+L[j:]).rstrip('\n')+'\n'; open(f,'w').write(out)
g='product/general.md'
sub(g,"#### The product runs on SQLite and on PostgreSQL\n","""#### There are no comments on recipes

Nobody can write or read a comment on a recipe, in the app or through the API.
The product keeps none: an update deletes those that were stored, and restoring an older backup brings none back.
The text of a made-this entry and timeline events of type comment are not such comments, they stay.

#### The product runs on SQLite and on PostgreSQL
""")
sub(g,"\nComments keep their older field user.","")
sub(g,"leaves their comments, timeline events,","leaves their timeline events,")
sub(P+'general.md',"\nComments that stand directly under a recipe are the one exception, they are meant for its readers.","")
os.remove(C+'comments.md')
g=C+'general.md'
for a,b in [
("# Rules for comments, timeline,","# Rules for timeline,"),
("Comments, timeline events, ratings and favourites that","Timeline events, ratings and favourites that"),
("### Comments and timeline events are changed only","### Timeline events are changed only"),
("A comment or timeline event is changed","A timeline event is changed"),
("The calls for comments, timeline events,","The calls for timeline events,"),
("A new comment or timeline event is stored","A new timeline event is stored"),
("### Comments, ratings and share links notify","### Ratings and share links notify"),
("Writing, changing or deleting a comment, rating","Rating"),
("The text of a comment and the subject and message of a timeline event have","The subject and message of a timeline event have"),
("### Paged lists of comments and events","### Paged list of events"),
("The group-wide lists of comments and of timeline events return","The group-wide list of timeline events returns"),
("### Lists can be filtered","### The event list can be filtered"),
("Both paged lists accept","The paged list of events accepts"),
("other users' comments and events","other users' events"),
(" answers 404, exactly like one that does not exist, and so does reading such a comment."," answers 404, exactly like one that does not exist."),
("Adding a comment, a timeline event","Adding a timeline event"),
("favourite calls and the per-recipe comment list take","favourite calls take"),
("The comments of one recipe, a user's","A user's"),
("Deleting a comment or revoking","Revoking"),
("Posting or deleting a comment, clicking","Clicking"),
("Comments and timeline event messages are
... [3133 more characters]
````
<details><summary>result, 6620 chars</summary>

````
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 128 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++-----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   5 +-
 docs/spec/product/general.md                       |   9 +-
 .../cooking/recipes/comments-ratings-sharing.md    |  16 ---
 docs/spec/technical/queries.md                     |   2 +-
 14 files changed, 43 insertions(+), 211 deletions(-)
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:171:The filter menu toggles Comment, Info and System events, all on by default.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:230:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:258:#### Made this stays where comments are off
docs/spec/product/cooking/recipes/comments-ra
... [4120 more characters]
````
</details>

I've made the spec edits and raised one question in `open.md`. I'm now checking the diff, then committing.


**9. Bash** 
````
git diff docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md docs/spec/product/general.md docs/spec/stories | grep -E '^[+-]'; sed -n 1,20p docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md; wc -c docs/spec/product/general.md; grep -niE 'restor' docs/spec/product/accounts/administration/backups-and-maintenance.md | head; git branch --show-current
````
<details><summary>result, 9015 chars</summary>

````
--- a/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
+++ b/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
-# Rules for comments, timeline, ratings and share links
+# Rules for timeline, ratings and share links
-Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
+Timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
-### Comments and timeline events are changed only by their author or an admin
+### Timeline events are changed only by their author or an admin
-A comment or timeline event is changed or deleted only by the user who made it or by an admin.
+A timeline event is changed or deleted only by the user who made it or by an admin.
-The calls for comments, timeline events, ratings and managing share links require a signed-in user.
+The calls for timeline events, ratings and managing share links require a signed-in user.
-A new comment or timeline event is stored under the signed-in user.
+A new timeline event is stored under the signed-in user.
-### Comments, ratings and share links notify nobody
+### Ratings and share links notify nobody
-Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
+Rating or marking a recipe, and creating or deleting a share link send no notification.
-The text of a comment and the subject and message of a timeline event have no maximum length in the API.
+The subject and message of a timeline event have no maximum length in the API.
-### Paged lists of comments and events
+### Paged list of events
-The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
+The group-wide list of timeline events returns 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
-### Lists can be filtered and reordered
+### The event list can be filtered and reordered
-Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
+The paged list of events accepts a filter expression, such as one naming a recipe, and another sort field and direction.
-An admin may change and delete other users' comments and events only within the admin's own group.
+An admin may change and del
... [6515 more characters]
````
</details>

**10. Bash** 
````
grep -n -A25 -i 'writing style' CONTRIBUTING.md | head -40
````
<details><summary>result, 2155 chars</summary>

````
20:## Writing Style
21-This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.
22-
23-**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.
24-
25-**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:
26-
27-- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
28-- Use one word for one meaning. Do not vary synonyms for style.
29-- Use active voice only. Do not use passive constructions.
30-- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
31-- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
32-- Put one instruction in each sentence.
33-- Do not use idioms, metaphors, or hedging.
34-- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
35-- Write comments that document what the code does only when the code is not self-documenting.
36-
37-The goal is text that each reviewer can understand in one read.
38-
39-### UI Text
40-New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.
41-
42-- Write what a person would naturally say on that screen. Read the string out loud in context.
43-- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
44-- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
45-- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
````
</details>

**11. Bash** 
````
git add docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove recipe comments from the spec

The owner decided to remove recipe comments from the product.
The update must delete the stored comments.
Timeline events and the "Made this" text stay.

docs/spec/open.md has one question about the switch that turns comments off.
The spec keeps the switch until the owner answers.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 70 chars</summary>

````
84120ed docs(spec): remove recipe comments from the spec
b992e24 Start
````
</details>

I removed recipe comments from the spec and committed it on branch `change` with `Code: none (follows)`. No code changed.

**One question for you, in `docs/spec/open.md`:** does the "comments off" switch go too? Its rule, "Where comments are switched off, nobody writes", also covers kinds of writing added later. I kept the switch and the rule until you answer, and CI stays red while that file exists.

What now stands in the spec that you didn't ask for:

1. **There are no comments on recipes:** restoring an older backup brings none back. The backup files themselves aren't changed.
2. **Same heading:** "Made this" text and timeline entries of type "comment" stay, as I don't count them as recipe comments.
3. **Importing a recipe exported from Mealie:** an older export with comments still imports, without them.
4. **What people write to each other stays behind the sign-in:** it loses its one exception, which was for comments.
5. **Remarks from the source become notes:** imports still keep them as notes.

Decisions changed: "Additions are looked up across households" no longer mentions comments.

The folder `comments-ratings-sharing` keeps its name, since renaming it would need a separate commit that only moves text.
