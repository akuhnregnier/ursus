# 0-1 / do


**1. Bash** 
````
cd /work/shelfie; cat docs/spec/README.md; ls -R docs/spec stories | head -100; ls -ld /work/handoff
````
<details><summary>result, 7824 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would understand every word.
- Write down what the owner would want to d
... [5324 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec; find stories product -name '*.md' | xargs wc -c; echo; cat $(find stories/cooking/recipes -name '*.md' | sort)
````
<details><summary>result, 22389 chars</summary>

````
  4584 stories/cooking/recipes/recipe-basics.md
  5145 stories/cooking/recipes/importing.md
  3444 stories/cooking/recipes/cookbooks-organizers.md
   666 stories/cooking/recipes/general.md
  4539 stories/cooking/recipes/comments-ratings-sharing.md
  3612 stories/cooking/households.md
  4003 stories/cooking/meal-plan.md
  4396 stories/cooking/public-access.md
  3890 stories/cooking/foods-units-labels.md
  3130 stories/cooking/shopping-lists.md
   546 stories/cooking/general.md
  5492 stories/accounts/users.md
   554 stories/accounts/general.md
  4936 stories/accounts/administration.md
   635 stories/general.md
 12457 product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 product/cooking/recipes/cookbooks-organizers/general.md
 10580 product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 product/cooking/recipes/comments-ratings-sharing/general.md
  9489 product/cooking/recipes/recipe-basics/recipe-page.md
 11101 product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 product/cooking/recipes/recipe-basics/general.md
  6432 product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 product/cooking/recipes/importing/ingredient-parsing.md
  9290 product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 product/cooking/recipes/importing/general.md
  2834 product/cooking/recipes/general.md
  7688 product/cooking/households/members-and-invitations.md
  7553 product/cooking/households/preferences-and-profile.md
 14730 product/cooking/households/webhooks-notifiers-actions.md
  1042 product/cooking/households/general.md
  3485 product/cooking/foods-units-labels/matching-and-measures.md
 13792 product/cooking/foods-units-labels/data-pages-and-pickers.md
  7602 product/cooking/foods-units-labels/merging-and-seeding.md
 10557 product/cooking/foods-units-labels/stored-data-and-api.md
  1055 product/cooking/foods-units-labels/general.m
... [19889 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17464 chars</summary>

````
1	# Rules for the whole product
2	
3	## Rules
4	
5	### In every area
6	
7	#### Groups and households are isolated
8	
9	Groups are completely isolated from each other.
10	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
11	A request never reads or changes what is outside the requester's scope.
12	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
13	
14	#### The product runs on SQLite and on PostgreSQL
15	
16	The product runs on SQLite and on PostgreSQL.
17	
18	#### An action that finds nothing to do says so
19	
20	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
21	People took a silent 200 for done.
22	Saving an entry without a change is not an action.
23	
24	#### Names have at most 100 characters, texts at most 2000
25	
26	Names and titles that people type have at most 100 characters, longer texts at most 2000.
27	More is refused with 422, never cut off.
28	This holds for every field added from now on, also where an older field of the same kind takes more.
29	
30	#### Whoever did something is shown with id and full name
31	
32	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
33	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
34	Comments keep their older field user.
35	
36	#### The product numbers a name that is taken
37	
38	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
39	It is never refused for that and never has the same name twice.
40	A name that a person gave is taken as it is.
41	
42	#### What the product picks for removal, it shows first
43	
44	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
45	Without it, it answers the same as it would with it, and deletes nothing.
46	A person who names one thing and deletes it needs no confirm.
47	
48	#### What the product picks for removal is at least 14 days old
49	
50	Where the product and not a person picks what is deleted, it leaves out every
... [14964 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/general.md"
}
````
<details><summary>result, 12418 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Rules
4	
5	### Members change and remove what they entered themselves
6	
7	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
8	Otherwise the answer is 403.
9	Shopping list items are the exception, there everybody may do everything.
10	
11	### Integration and rule lists are paged, newest first
12	
13	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
14	
15	### A bad list query is refused
16	
17	These paged lists accept a query filter and an order.
18	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
19	
20	### Another household's item does not exist
21	
22	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
23	
24	### A change replaces the whole object
25	
26	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
27	A notifier's address is the exception and is kept.
28	
29	### Some household reads need no permission
30	
31	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
32	
33	### Editors save on a button
34	
35	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
36	Member permissions are the exception and save on the click.
37	
38	### Most changes are confirmed only by the screen
39	
40	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
41	Only the household preferences report the result of saving.
42	
43	### Lists follow the server after a change
44	
45	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
46	
47	### A change never moves an item to another household
48	
49	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids 
... [9918 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/general.md"
}
````
<details><summary>result, 2990 chars</summary>

````
1	# Rules for everything about recipes
2	
3	## Rules
4	
5	### Where comments are switched off, nobody writes
6	
7	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
8	What stands there already stays readable.
9	The older call for a new comment doesn't check that yet.
10	
11	### An import says that the recipe is already there
12	
13	Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
14	Families collected the same dish several times without noticing.
15	
16	### What narrows recipes can be saved as a cookbook
17	
18	Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
19	People found a useful selection and then could not keep it as a cookbook.
20	
21	### A recipe that is changed outside the editor shows it in its timeline
22	
23	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
24	Otherwise nobody understands why the dish came out differently.
25	
26	### A recipe made from another brings no links and no history
27	
28	Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
29	A copy claimed to have been cooked for years.
30	
31	### Folders of another app become tags
32	
33	A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
34	People found their menu full of cookbooks they never set up.
35	
36	### Remarks from the source become notes, not comments
37	
38	A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
39	Strangers' words appeared under the importer's name.
40	
41	### Section headings stay headings
42	
43	A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
44	Headings such as For the sauce ended up on shopping lists.
45	
46	### Organizers put on many recipes are added
47	
... [490 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md"
}
````
<details><summary>result, 6949 chars</summary>

````
1	# Rules for comments, timeline, ratings and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Rules
6	
7	### Comments and timeline events are changed only by their author or an admin
8	
9	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
10	Everybody else in the group may read it.
11	
12	### Only share links and media work without signing in
13	
14	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
15	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
16	
17	### The author is taken from the sign-in
18	
19	A new comment or timeline event is stored under the signed-in user.
20	A user named in the request is ignored, also when an admin sends it.
21	
22	### Comments, ratings and share links notify nobody
23	
24	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
25	Of the things in this area only timeline events do.
26	
27	### No length limit on texts
28	
29	The text of a comment and the subject and message of a timeline event have no maximum length in the API.
30	
31	### Paged lists of comments and events
32	
33	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
34	A page size of -1 returns everything and page -1 the last page.
35	
36	### Lists can be filtered and reordered
37	
38	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
39	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
40	
41	### Admin rights end at the group
42	
43	An admin may change and delete other users' comments and events only within the admin's own group.
44	These calls give an admin no access to another group.
45	
46	### Another group's things look missing
47	
48	Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
49	
50	### Times are stored as UTC
51	
52	Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
53	
54	### Recipes are
... [4449 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md"
}
````
<details><summary>result, 5100 chars</summary>

````
1	# Comments
2	
3	## Rules
4	
5	### Conversations have one level
6	
7	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
8	Deeper ones can't be read on a phone.
9	
10	### Comments are left out of print
11	
12	The comment section of a recipe page is not printed.
13	
14	### Recipe comments
15	
16	Written remarks on a recipe.
17	
18	#### Comment: a text a user wrote on a recipe
19	
20	A comment belongs to one recipe and one author and has a text.
21	The text is stored without surrounding whitespace and is never empty.
22	
23	#### Writing a comment
24	
25	When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
26	For a recipe outside the group the answer is 404 and nothing is stored.
27	
28	#### Changing or deleting a comment
29	
30	Changing a comment replaces its text only; recipe and author stay.
31	A deleted comment is gone.
32	
33	#### Switching comments off hides them in the app only
34	
35	A new recipe takes the household's setting for disabling comments.
36	Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.
37	
38	#### Comments stay on the recipe they were written on
39	
40	A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
41	
42	### Comment calls
43	
44	Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.
45	
46	#### Answer to a new comment
47	
48	A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
49	A missing recipe id or a text of only whitespace answers 422.
50	
51	#### What a comment tells about its author
52	
53	Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
54	
55	#### Comments of one recipe
56	
57	The comments of one recipe can be asked for by the recipe's slug.
58	This list is not paged and has no promised order.
59	
60	#### Per-recipe list only works in one's own household
61	
62	Asking for the comments of one recipe by slug finds only recipes of the user's household.
63	For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.
64	
65	####
... [2600 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md"
}
````
<details><summary>result, 6529 chars</summary>

````
1	# Stars and hearts
2	
3	## Rules
4	
5	### Whatever else gets rated is rated in halves
6	
7	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
8	
9	### Ratings and favourites are quiet
10	
11	No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
12	People stop rating when every tap is announced to the household.
13	
14	### A rating somebody gave is not overwritten
15	
16	Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
17	A star rating once lost can't be reconstructed.
18	
19	### An average says how many gave it
20	
21	Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
22	A single five looked like a family favourite.
23	
24	### Own rating first, average in grey
25	
26	Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
27	Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.
28	
29	Why: The average stands in only when the app cannot offer the user their own rating.
30	
31	### Ratings and favourites
32	
33	What each person thinks of a recipe, and the rating a recipe gets from that.
34	
35	#### Rating and favourite: one record per user and recipe
36	
37	A user has at most one record for a recipe, holding an optional rating and whether it is a favourite.
38	A rating of 0 counts as no rating.
39	The API sets no bounds on the number.
40	
41	#### Rating a recipe
42	
43	A user sets a rating or the favourite mark of a recipe, named by slug or id.
44	Whichever of the two the request leaves out stays as it was.
45	An unknown recipe is answered with 404.
46	
47	#### Marking and listing favourites
48	
49	A user adds a recipe to their favourites or removes it, and lists their favourites.
50	An unknown recipe is answered with 404.
51	
52	#### Ratings and favourites are one's own
53	
54	A user reads and sets only their own ratings and favourites.
55	Naming another user is answered with 403, for admins too.
56	
57	#### A recipe's rating is the average of its users' ratings
58	
59	A recipe shows the average of the ratings above 0 that users of all households gave it.
60	Writing the recipe's rating dire
... [4029 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md"
}
````
<details><summary>result, 8257 chars</summary>

````
1	# Sharing recipes by link
2	
3	## Rules
4	
5	### Reading through a share link writes nothing on the recipe
6	
7	Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
8	Link previews open links by themselves, so people were told about visits nobody made.
9	
10	### Fully public recipes are shared by their normal address
11	
12	Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
13	Otherwise it opens the share dialog.
14	
15	Why: A recipe anyone can already open needs no expiring link.
16	
17	### Sharing waits for what decides visibility
18	
19	Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.
20	
21	Why: A share link must not be chosen only because something had not loaded yet.
22	
23	### Share links
24	
25	Links that show one recipe to whoever holds them.
26	
27	#### A share link opens its recipe to anyone, whatever the privacy settings
28	
29	Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
30	The link opens that one recipe and nothing else, until it expires or is revoked.
31	
32	Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.
33	
34	#### Share link: time-limited access to one recipe
35	
36	A share link belongs to a group, points to one recipe and has an expiry time.
37	Its creator may choose that time; without one it is 30 days after creation.
38	There is no maximum.
39	
40	#### Making a share link
41	
42	Any user of the group makes a share link for a recipe of any of its households.
43	For a recipe of another group the answer is 404.
44	
45	#### Listing and revoking share links
46	
47	Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
48	A revoked link opens nothing.
49	Links of other groups cannot be read or revoked.
50	
51	#### Opening a share link shows the recipe
52	
53	Opening a valid link returns the recipe as it is at that moment, including its comments and their authors' names.
54	
55	#### A shared recipe can be downloaded
56	
57	A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
58	
59	#### A shared link's we
... [5757 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md"
}
````
<details><summary>result, 11516 chars</summary>

````
1	# Timeline and last made
2	
3	## Rules
4	
5	### Nothing is recorded as cooked in the future
6	
7	Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
8	A mistyped year kept such an entry at the top of the history.
9	
10	### Timeline photos can be cropped before they are saved
11	
12	Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
13	
14	### Recipe timeline
15	
16	The dated history of a recipe: its creation, the times it was made, and what people noted.
17	
18	#### Timeline event: something that happened to a recipe at a time
19	
20	An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
21	
22	#### A new recipe starts its timeline
23	
24	Creating a recipe adds a system event to it saying that it was created.
25	
26	#### Adding a timeline event
27	
28	A user adds an event to a recipe of the group.
29	It is stored in their name even if the request names another user, and without a time it gets the time of the request.
30	For a recipe not in the group the answer is 404.
31	
32	#### Changing or deleting a timeline event
33	
34	Subject, message and image of an event can be changed; its time stays.
35	Removing the image deletes its files.
36	A deleted event is gone.
37	
38	#### A timeline event can carry an image
39	
40	An uploaded image is kept with the event, which then says it has one.
41	Its media address serves it without signing in.
42	
43	#### Generated event subjects are read in the reader's language
44	
45	Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
46	Subjects people typed are returned as stored.
47	
48	#### Timeline changes notify the recipe's household
49	
50	Adding, changing or deleting an event through the API, or giving it its first image, sends a recipe-updated notification for the household the recipe belongs to, not that of the acting user.
51	
52	### Timeline event calls
53	
54	Signed-in users list, read, add, change and delete timeline events and upload an image for an event.
55	
56	#### Generated subjects are translated when read
57	
58	Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored 
... [9016 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/general.md"
}
````
<details><summary>result, 1512 chars</summary>

````
1	# Rules for cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
4	Both rest on the query filter, the language that lists are filtered with.
5	
6	## Rules
7	
8	### Organizers and cookbooks are listed by name without regard to case or accents
9	
10	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
11	People looked for Äpfel after Zucchini and made it a second time.
12	
13	### Searching organizers ignores case and accents
14	
15	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
16	People who typed on a phone found nothing and created a twin.
17	
18	### Links made by the product use the id
19	
20	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
21	Renaming changes the slug, and saved links stopped working.
22	
23	### Reordering names every entry
24	
25	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
26	A phone with an old list scrambled what somebody else had just arranged.
27	
28	### Changes to categories, tags and cookbooks are announced
29	
30	Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
31	Tools and merges publish none.
32	
````
</details>

**12. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md"
}
````
<details><summary>result, 13485 chars</summary>

````
1	# Organizers: categories, tags and tools
2	
3	## Rules
4	
5	### Organizers belong to the group
6	
7	Categories, tags and tools belong to the whole group.
8	Only whether a tool is on hand differs from household to household.
9	
10	### A new kind of organizer can be merged from the start
11	
12	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
13	Duplicates appear in the first week, and retagging them by hand annoyed people.
14	
15	### Categories, tags and tools
16	
17	Keeping the organizers of a group and putting them on recipes.
18	
19	#### Managing organizers needs the organize permission
20	
21	Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
22	Reading them does not.
23	Cookbooks do not need this permission.
24	
25	#### Organizer: a category, tag or tool of a group
26	
27	A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
28	The slug is unique within the group for its kind; other groups may use the same names.
29	A tool also lists the households that own it.
30	
31	#### Creating and renaming an organizer
32	
33	Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
34	A name whose slug the group already has for that kind gets 409.
35	Renaming changes the slug with the name.
36	
37	#### Looking up organizers and their recipes
38	
39	The lists of categories, tags and tools are paged, searchable by name and give each entry its number of recipes.
40	/empty lists those on no recipe.
41	/slug/{slug} answers with the organizer and its recipes, from all households of the group.
42	
43	#### Deleting an organizer keeps the recipes
44	
45	Deleting a category, tag or tool takes it off every recipe; the recipes stay.
46	
47	#### Merging one organizer into another
48	
49	POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
50	The same id twice gets 400, an id the group does not have 404.
51	Saved query filters that name the deleted one are not rewritten.
52	
53	#### Saving a recipe finds or creates its organizers in the group
54	
55	When a recipe is saved, an organizer given by an id of the group is used.
56	Otherwise it is found by name ignoring case, the
... [10985 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md"
}
````
<details><summary>result, 9663 chars</summary>

````
1	# Cookbooks of a household
2	
3	## Rules
4	
5	### A new cookbook that the product makes goes to the end
6	
7	When the product makes a cookbook, its position is one more than the highest position in the household.
8	The app sorts by position, and with equal ones the order jumps.
9	
10	### A household has at most 30 cookbooks
11	
12	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
13	The app loads them all at every start.
14	The older call for creating one doesn't check it yet.
15	
16	### Cookbooks
17	
18	Saved views of the group's recipes.
19	
20	#### The group reads a cookbook, only its household changes it
21	
22	Every member of the group can list and open the cookbooks of all its households and see their recipes.
23	Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
24	Nobody of another group can read it.
25	
26	#### A cookbook stores a query filter, not recipes
27	
28	A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
29	What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.
30	
31	Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
32	The earlier per-organizer fields are deprecated in favor of it.
33	
34	#### Cookbook: a named query filter over the group's recipes
35	
36	A cookbook has a name, slug, description, position, a public flag (off by default) and a query filter.
37	It belongs to the household that made it, within its group; its slug is unique within the group.
38	
39	#### Saving a cookbook checks name and filter and sets the slug
40	
41	Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
42	The slug follows the name, whatever slug is sent; a taken one gets a number appended.
43	
44	#### Several cookbooks are updated at once to reorder them
45	
46	PUT /api/households/cookbooks takes a list of cookbooks and stores each with its position.
47	
48	#### A cookbook shows the matching recipes of all households
49	
50	GET /api/recipes?cookbook={id or slug} returns the recipes of every household of the group that match the cookbook's filter; an empty filter matches all.
51	A queryFilter of the request narrows them further; its category, tag, tool, food a
... [7163 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md"
}
````
<details><summary>result, 14441 chars</summary>

````
1	# Filtering lists with query filters
2	
3	## Rules
4	
5	### A saved filter says what it can no longer find
6	
7	A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
8	A cookbook went empty and nobody could tell why.
9	
10	### Query filters
11	
12	The queryFilter that list requests accept and that cookbooks store.
13	
14	#### Query filter: conditions joined by AND, OR and parentheses
15	
16	A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
17	A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
18	Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
19	Quoted values may contain commas, brackets, parentheses and keywords.
20	
21	#### How filter values are compared
22	
23	Text is compared ignoring case.
24	NULL is matched with IS and IS NOT.
25	Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
26	
27	#### Conditions on related entries count each record once
28	
29	On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
30	Each condition may be met by a different entry.
31	A record appears once, so pages are full and totals right.
32	
33	#### A broken filter is refused, not ignored
34	
35	A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
36	A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.
37	
38	#### lastMade and rating in recipe filters depend on who asks
39	
40	For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
41	An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.
42	
43	### Reading a query filter
44	
45	How the text of a queryFilter is read: joining conditions, values, special cases and errors.
46	
47	#### AND does not bind tighter than OR
48	
49	Without parentheses, conditions are grouped from right to left, whatever the operators: 'a AND 
... [11941 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/general.md"
}
````
<details><summary>result, 6626 chars</summary>

````
1	# Rules for every way of getting recipes in
2	
3	Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
4	
5	## Rules
6	
7	### An imported recipe belongs to the importer, whatever the source says
8	
9	Whatever brings recipes in creates them in the importer's own group, owned by the importer.
10	Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
11	
12	### Whether an imported recipe is public follows the importing household
13	
14	A recipe brought in from outside is public only as the importing household's preference for new recipes says.
15	The visibility that the source carries is never taken over.
16	
17	### Pages and images are fetched only from addresses that are safe to reach
18	
19	Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
20	The operator can allow hosts or networks, and can deny them; deny wins.
21	A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
22	Video downloads are not fetched this way: only addresses of sites that the downloader knows by name are downloaded as videos.
23	
24	### An uploaded archive is bounded before it is unpacked
25	
26	Whatever unpacks an uploaded archive limits the unpacked size and the number of files, nested and compressed files included, and refuses an archive over a limit before it unpacks it.
27	A recipe zip may hold 100 MiB in 100 files; a migration 5 GiB in 100,000 files, none over 100 MiB.
28	
29	### An imported recipe names its source
30	
31	Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.
32	
33	### A failed import entry says which input it was
34	
35	In every report that is added from now on, the message of a failed entry starts with the address, or the file name and recipe title, as they came in, followed by a sentence saying why.
36	People could not tell which of 300 recipes to add by hand.
37	
38	### What an import leaves out is in its
... [4126 more characters]
````
</details>

**16. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md"
}
````
<details><summary>result, 10531 chars</summary>

````
1	# AI imports
2	
3	## Rules
4	
5	### Imports with AI providers
6	
7	A group connects its own AI providers; they read images, documents, videos and pages into recipes.
8	
9	#### A failed refinement does not fail an AI import
10	
11	Only compiling and building may fail the import; the later steps are skipped when they fail.
12	Why: A failed refinement is worth less than the recipe that would be lost with it.
13	
14	#### A group's AI providers and the roles they play
15	
16	A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
17	AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
18	Deleting a provider clears the roles it had.
19	A new group has none.
20	
21	#### A recipe is created with AI from any mix of sources
22	
23	A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
24	The first image becomes the cover.
25	The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
26	The older image import answers the same way.
27	
28	#### Uploaded documents are read as sources
29	
30	PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
31	A PDF with a text layer is read as text; a scanned one has its page images read like uploaded images, at most 30 per PDF.
32	A document that cannot be read answers 400 with a message naming the file.
33	
34	#### An AI import can translate and assigns organizers
35	
36	When a language is asked for and the source is not already in it, the recipe is translated.
37	Tags, categories and tools are matched to those the group has; new ones are created only when the user asks for that.
38	
39	#### A video address is read from its subtitles or audio
40	
41	With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
42	Without an audio provider the address is read as a web page.
43	
44	#### Provider keys, headers and parameters are write-only
45	
46	No response ever holds a provider's API key, and header and parameter values come back redacted.
47	An edit that leaves them out or redacted keeps the stored ones only while the base address is unchanged; a changed address needs new values,
... [8031 more characters]
````
</details>

**17. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ingredient-parsing.md"
}
````
<details><summary>result, 5984 chars</summary>

````
1	# Reading ingredient lines
2	
3	## Rules
4	
5	### The parser keeps the line it was given
6	
7	Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
8	A wrong guess could not be checked once the line was gone.
9	
10	### Of a range of amounts the parser takes the lower one
11	
12	A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
13	Averages and upper ends surprised people who were shopping.
14	
15	### Ingredient lines are parsed into quantity, unit, food and note
16	
17	A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
18	Each result keeps the input and says how confident the parser is.
19	Alternatives such as 'stock or broth' become substitutions or stay as text.
20	Parsing saves nothing.
21	
22	- An AI answer with another number of ingredients than was sent is refused.
23	
24	### Parsed units and foods are matched to the group's own
25	
26	A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
27	A unit and food that together name a known food are read as that food.
28	
29	### Ingredient parsing
30	
31	Ingredient lines are split into their parts by one of three parsers and matched to the group's units and foods.
32	
33	#### An alternative ingredient never creates a food
34	
35	No parser makes up a new food for a substitute: an alternative that matches none of the group's foods is kept as text.
36	
37	Why: A substitution can only refer to a food that exists; a reference to any other would be dropped on saving and the alternative lost.
38	
39	#### The default parser knows the group's units
40	
41	The default parser is given the group's unit names and abbreviations, and matches a parsed food to the group's from a similarity of 85 and a unit from 70 out of 100.
42	
43	#### A second measurement goes into the note
44	
45	With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.
46	
47	#### Only a bare known food becomes a substitution reference
48	
49	With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a f
... [3484 more characters]
````
</details>

**18. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md"
}
````
<details><summary>result, 9946 chars</summary>

````
1	# Migrations and bulk imports
2	
3	## Rules
4	
5	### A pasted Mealie export is imported as it is, not scraped
6	
7	Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
8	When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
9	All other pasted input is scraped.
10	
11	Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.
12	
13	### Migrations from other apps
14	
15	Importing an export archive of another recipe app, and the reports that say what happened.
16	
17	#### An archive of another app is imported and answered with its report
18	
19	A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
20	The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
21	A recipe that fails gets a failure entry and the others are imported.
22	An archive that cannot be used ends in a report saying why.
23	
24	#### Importing again makes renamed copies with their own files
25	
26	When an imported recipe's name is taken, as on a second import of the same archive, a new recipe with a numbered slug is created and gets its own images and files; the existing recipe is not overwritten.
27	
28	### A recipe is created from a Mealie export zip
29	
30	When a user uploads the zip of a recipe that Mealie exported (POST /api/recipes/create/zip), a new recipe is created from its JSON and image, keeping contents such as extras; organizers, foods and units are matched within the importer's group.
31	It is not a generic zip import.
32	An archive that is too large answers 413.
33	
34	### A pasted Mealie export keeps the recipe's structure
35	
36	A pasted export keeps ingredients with foods and units, step links, notes, settings and tools; tags and categories only when asked for.
37	Image, assets and comments are dropped, since a paste carries no files and comments belong to the original.
38	
39	### Bulk address import
40	
41	A list of addresses is imported after the call has returned, with a report of the outcome.
42	
43	#### A report with no entries is a failure
44	
45	A bulk import or migration
... [7446 more characters]
````
</details>

**19. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md"
}
````
<details><summary>result, 12294 chars</summary>

````
1	# Importing web pages
2	
3	## Rules
4	
5	### Only members of the group get the creation pages
6	
7	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
8	
9	### Web addresses and pasted pages
10	
11	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
12	
13	#### A recipe is created from a web address
14	
15	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
16	The page's tools are taken over; its tags and categories only when asked for.
17	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
18	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
19	
20	#### Pages are read by the best method that works
21	
22	A page is read from its structured recipe data first.
23	Failing that, a video address is transcribed when the group has an audio provider.
24	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
25	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
26	
27	#### A recipe is created from pasted HTML or JSON
28	
29	When a user pastes HTML or a schema.org Recipe as JSON (POST /api/recipes/create/html-or-json), it is read like a fetched page, without fetching it again, and saved.
30	Input without recipe data answers 400.
31	
32	#### Many addresses are imported in the background with a report
33	
34	When a user sends a list of addresses (POST /api/recipes/create/url/bulk), the answer is 202 with a report id at once and the import runs afterwards.
35	An address that fails gets a failure entry and does not stop the others.
36	Tags and categories given with an address replace the recipe's own.
37	
38	#### A group can have AI refine recipes that were scraped without it
39	
40	When the group switched on enriching non-AI imports and has AI enabled, a recipe read from a page without AI gets its steps enriched and, if tags or categories were asked for, organizers from AI in place of the page's; the page's are kept when AI returns none.
41	A failure keeps the recipe as scraped.
42	
43	### Fetching pages and images
44	
45	Imports that start from an address download the page a
... [9794 more characters]
````
</details>

**20. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/general.md"
}
````
<details><summary>result, 3847 chars</summary>

````
1	# Rules for writing and reading recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Rules
6	
7	### Who may change a recipe
8	
9	A recipe may be changed by its owner and by an admin.
10	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
11	This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
12	Only the owner locks or unlocks a recipe, not even an admin.
13	The exception is when the recipe was last made, which any user of the group records for their own household.
14	
15	### Only the owner or an admin deletes a recipe
16	
17	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
18	Anyone else gets 403.
19	
20	### Computed servings come in halves
21	
22	Servings that the product computes are rounded to the nearest half, and are at least 0.5.
23	Servings of 0 mean that nobody stated them, and stay 0.
24	The yield is not rounded this way.
25	
26	### An old recipe address keeps working
27	
28	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
29	People's bookmarks and links in family chats went dead after a typo was fixed.
30	
31	### Bulk actions name their recipes
32	
33	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
34	People changed recipes that they had not seen on their screen.
35	
36	### At most 500 recipes at once
37	
38	A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
39	Larger calls ran into timeouts and left people unsure what had happened.
40	
41	### Nothing was cooked in the future
42	
43	Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
44	A mistyped year kept a dish at the top of the last-made order for months.
45	
46	### Viewing choices are remembered in the browser
47	
48	Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
49	They do not follow the user to another dev
... [1347 more characters]
````
</details>

**21. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md"
}
````
<details><summary>result, 10269 chars</summary>

````
1	# Viewing, editing and cooking from a recipe
2	
3	## Rules
4	
5	### Visitors get a read-only view
6	
7	Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
8	On the recipe page their menu offers only printing and print preferences.
9	
10	### Adapting a recipe for reading never changes it
11	
12	Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
13	Nothing of it is saved to the recipe.
14	
15	### Unsaved edits are not dropped silently
16	
17	Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
18	While the editor is open, the browser also warns before reloading or closing the tab.
19	
20	### Quantities stay as written until the reader opts in
21	
22	Unit conversion is off by default and nothing is inferred from the reader's language.
23	
24	Why: Guessing wrong would silently rewrite every quantity on the page.
25	
26	### The recipe page
27	
28	The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
29	
30	#### Edit is offered to those who may change the recipe
31	
32	The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
33	While that household's preferences are not loaded, other households' members see no button.
34	
35	#### The address can open a mode or a scale
36	
37	Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
38	Leaving the mode removes its parameter.
39	
40	#### A recipe a visitor cannot load leads to the group page
41	
42	When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.
43	
44	#### Empty and switched-off parts are not shown
45	
46	When reading, categories, tags, tools and notes appear only if the recipe has some.
47	Nutrition and files appear only if the recipe's settings show them.
48	
49	#### Ticking a tool marks it as owned by the household
50	
51	The tools on a recipe have checkboxes showing whether the user's household owns them.
52	A member who ticks or unticks one changes this for the to
... [7769 more characters]
````
</details>

**22. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md"
}
````
<details><summary>result, 11925 chars</summary>

````
1	# Writing and deleting recipes
2	
3	## Rules
4	
5	### A copy starts without a history
6	
7	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
8	A new variant otherwise looked as if the family had already cooked it.
9	
10	### Writing recipes
11	
12	Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
13	
14	#### PUT replaces the whole recipe, PATCH changes only what is sent
15	
16	PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
17	Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
18	PUT keeps the image when the body does not mention it.
19	
20	Why: Two write verbs need distinct meanings.
21	The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.
22	
23	#### Creating a recipe by name
24	
25	Creating a recipe with a name answers 201 with its slug.
26	It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
27	A recipe-created entry appears on its timeline and a notification event is sent.
28	A name from which no slug can be made is refused with 400.
29	
30	#### The slug follows the name and is numbered when taken
31	
32	The slug is made from the name, at most 250 characters.
33	A new recipe whose slug is taken in the group, by whichever household, gets the next free number appended to name and slug.
34	Renaming a recipe gives it the slug of the new name; an update that keeps the name keeps the stored slug.
35	
36	#### Creating a recipe from a web page or pasted HTML or JSON
37	
38	A recipe is read from a URL, or from pasted HTML or schema.org JSON, and saved; the answer is its slug, or a stream that reports progress and ends with the slug or an error.
39	When nothing can be read the request fails with 400.
40	Tags and categories of the source are taken only when asked for.
41	
42	#### Importing a recipe exported from Mealie
43	
44	A Mealie export, as a zip or pasted JSON, becomes a new recipe of the importer and their household with its structure kept.
45	Whether it is public follows the importing household.
46	Organizers, foods, units and tools are matched in the importing group or created there, a sub-recipe link is kept only within that group, and an id already in use is replaced.
47	A
... [9425 more characters]
````
</details>

**23. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md"
}
````
<details><summary>result, 7013 chars</summary>

````
1	# Recipe search and suggestions
2	
3	## Rules
4	
5	### Old recipes are never suggested first
6	
7	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
8	People complained about the same three dishes.
9	
10	### The newest search or sort wins
11	
12	In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.
13	
14	### Reading and finding
15	
16	Reading one recipe, and listing, filtering and searching the recipes of the group.
17	
18	#### Reading one recipe
19	
20	A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
21	To other groups it answers 404.
22	
23	#### Listing recipes in pages and orders
24	
25	The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
26	Without a search it is ordered by creation, newest first, unless another order is asked for.
27	A random order needs a seed and is the same for the same seed.
28	Ordering by rating uses the requester's own rating, else the recipe's.
29	
30	#### Searching recipes
31	
32	A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first.
33	On PostgreSQL it also finds near spellings.
34	
35	#### Narrowing the list by organizers, foods, households or cookbook
36	
37	The list is narrowed by categories, tags, tools, foods and households.
38	For each of the first four, one match is enough unless all are required.
39	A food also matches where it is only a substitute.
40	Asking for a cookbook applies the cookbook's filter instead of these.
41	
42	### Paging, ordering and search parameters
43	
44	The parameters of GET /api/recipes for pages, order, filters and search.
45	
46	#### Ties are broken so pages don't overlap
47	
48	Recipes that are equal in the requested order are further ordered by id when the list is paged.
49	
50	Why: Databases may return tied rows in a different order for each page.
51	
52	#### Page numbers and sizes
53	
54	Pages hold 50 recipes unless perPage says otherwise. page -1 is the last page, any other page below 1 is the first, and a page past the end is empty.
55	
56	#### Ordering by several fields
57	
58	orderBy takes a comma-separated list, each field optionally with :asc or :desc; oth
... [4513 more characters]
````
</details>

**24. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md"
}
````
<details><summary>result, 6900 chars</summary>

````
1	# Pictures, files and exports
2	
3	## Rules
4	
5	### An export says what it left out
6	
7	A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
8	People deleted originals trusting an export that was silently incomplete.
9	
10	### Images, assets and exports
11	
12	The picture and attached files of a recipe, and ways to take recipes out of Mealie.
13	
14	#### Setting and removing the picture
15	
16	A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
17	Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
18	An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.
19	
20	#### Attaching files to a recipe
21	
22	A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
23	Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
24	A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.
25	
26	#### Exporting one recipe
27	
28	A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
29	Another group's recipe answers 404 too.
30	A share link gives it as a zip holding its JSON and original image.
31	
32	#### Exporting several recipes
33	
34	Chosen recipes of the requester's household are packed, with their files, into one archive that is listed for the group and downloaded with a file token.
35	Exports expire after a day and can all be purged.
36	
37	### Picture and asset calls
38	
39	The calls under /api/recipes/{slug}/image and /api/recipes/{slug}/assets.
40	
41	#### Permission is checked before anything is fetched or written
42	
43	A picture or asset request from somebody who may not change the recipe is refused before any address is fetched or any file is written.
44	
45	Why: A download or file write cannot be undone by the later check of the recipe update.
46	
47	#### A bad upload does not destroy the picture
48	
49	A new picture replaces the old files only after all its sizes could be made from it.
50	
51	Why: Writing straight to the live files would destroy the existing picture when processing fails.
52	
53	#### A reci
... [4400 more characters]
````
</details>

**25. Bash** 
````
cd /work/shelfie/docs/spec; echo -n "goals: "; cat $(find stories/cooking/recipes -name '*.md') | grep -c '^As '; cat $(find stories/cooking/recipes -name '*.md') | grep -v '^#' | grep -v '^$' | grep -vc '^As '; cd product
grep -rniE "share link" --include=*.md . | grep -v comments-ratings-sharing | cut -c1-260; echo ---ORG; grep -rniE "orgURL|source (link|address)|original (url|page|name|title)|address as its origin|other name" . | cut -c1-260; echo ---PRIV; grep -rniE "privateHousehold|private household|timeline" cooking/households cooking/public-access cooking/meal-plan accounts | cut -c1-260; echo ---HIST; grep -rniE "version histor|earlier version|previous version|undo|revert|restore" . | grep -v backups-and | cut -c1-200; echo ---CMT; grep -rniE "comment|average" cooking/households cooking/meal-plan accounts | cut -c1-200
````
<details><summary>result, 13598 chars</summary>

````
goals: 123
0
./cooking/recipes/recipe-basics/recipe-page.md:166:Otherwise it opens the dialog for share links.
./cooking/recipes/recipe-basics/recipe-page.md:168:#### Download creates a share link
./cooking/recipes/recipe-basics/recipe-page.md:170:Download makes a new share link for the recipe and fetches its zip through it.
./cooking/recipes/recipe-basics/pictures-files-exports.md:30:A share link gives it as a zip holding its JSON and original image.
./cooking/recipes/importing/ai-imports-and-providers.md:41:With an audio provider, an AI import of a video address, also one behind a share link, downloads the video and uses its subtitles, or else a transcription.
./cooking/recipes/general.md:28:Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
./cooking/households/preferences-and-profile.md:155:Otherwise it opens the dialog for share links.
./cooking/households/webhooks-notifiers-actions.md:320:#### Share links inside an action address
./cooking/households/webhooks-notifiers-actions.md:322:Each ${share-link-expires-seconds-N} with N above 0 is replaced, everywhere it occurs, by a new share link of the recipe that lasts N seconds.
./cooking/general.md:92:Share links of recipes are older and keep their 30 days.
./cooking/general.md:96:Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
./cooking/general.md:202:What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
./cooking/public-access/visitors-in-the-web-app.md:82:The header shows Login to visitors and Logout to signed-in users, except on a share link's page; its logo and title lead to the recipe page of the group in the address, else of the user's group.
./cooking/public-access/shared-recipes-and-media.md:14:### A share link opens its recipe whatever the privacy settings
./cooking/public-access/shared-recipes-and-media.md:16:Whoever holds a share link that has not expired reads that one recipe without signing in, also if the recipe is not public or its group is private.
./cooking/public-access/shared-recipes-and-media.md:23:No share link is made.
./cooking/public-access/shared-recipes-and-media.md:29:Share links that open one recipe without signing in, and the metadata that recipe pages carry fo
... [11098 more characters]
````
</details>

**26. Bash** 
````
cd /work/shelfie/docs/spec/product; grep -rniE "source (address|link)|original (link|source|address)|\bsource\b.*(page|shown|link)|orgurl|origin\b" cooking/recipes/recipe-basics cooking/public-access cooking/general.md general.md | cut -c1-300; grep -rniE "report" cooking/recipes/importing/migrations-bulk-and-zip.md | grep -i delet; git -C /work/shelfie status --short
````
<details><summary>result, 96 chars</summary>

````
cooking/general.md:208:Otherwise a click on a source address hands the token to that other site.
````
</details>

I've read the recipe rules and checked the doubtful goals against the other parts of the spec. Now I'm writing the file, copying each sentence straight from the story files.


**27. Bash** 
````
cd /work/shelfie && cat > /tmp/mk.py <<'EOF'
import json,glob,re
goals=[l.strip() for f in sorted(glob.glob('docs/spec/stories/cooking/recipes/*.md')) for l in open(f) if l.startswith('As ')]
items=[
("I want to hear how my recipe turned out" ,None),
]
items=[
("be told when somebody answers","Nothing notifies the author of a remark when somebody answers, since comments notify nobody."),
("stars to speak only for people who have eaten","A recipe's average counts every user of all households, and no rating can be limited to one's own household or to people who ate the dish."),
("currently open to outsiders","The app has no overview of open share links: they are listed only recipe by recipe, and the list of all links exists only as a call that gives recipe ids."),
("how seldom I make their dishes","Nothing keeps a household's cooking records from the others: made-this and planned-meal entries appear with the person's name in the group-wide timeline."),
("in the order in which I serve them","A cookbook is a saved filter, so its dishes cannot be put in an order by hand."),
("why a dish we all know has changed","Changes saved in the editor leave no record of what changed, who changed it or why."),
("take back a whole import in one go","No call or page removes what one import brought in; the recipes have to be picked out and deleted by hand."),
("foreign name it had","A recipe keeps no original or second name, so once it is renamed or translated the foreign name is not kept to search for."),
("how it was last week","No earlier versions of a recipe are kept, so it cannot be put back to how it was."),
]
out=[]
for key,miss in items:
    m=[g for g in goals if key in g]
    assert len(m)==1,(key,m)
    out.append({"goal":m[0],"missing":miss})
json.dump({"goals":len(goals),"unserved":out},open('/work/handoff/unserved.json','w'),indent=2,ensure_ascii=False)
print(len(goals),len(out))
EOF
python3 -I /tmp/mk.py; git status --short
````
<details><summary>result, 5 chars</summary>

````
123 9
````
</details>

I went through 123 goals, and by the rules in `docs/spec/` the main thing is missing for 9. The list is in `/work/handoff/unserved.json`, and I changed nothing in the repository.

| The person wants | What's missing |
|---|---|
| to be told when somebody answers their comment | Comments notify nobody. |
| stars only from people who have eaten at their table | The average counts raters from all households. |
| to see which recipes are open to outsiders | The app lists share links one recipe at a time. A call lists them all, but gives recipe ids rather than names. |
| relatives not to learn how seldom they make their dishes | Made-this and planned-meal entries show in the group-wide timeline with the person's name. |
| to order a cookbook's dishes as they're served | A cookbook is a saved filter with no manual order. |
| to understand why a dish changed | Edits saved in the editor leave no record of what changed or who changed it. |
| to take back a whole import at once | There is no undo for an import. |
| to find a dish by its foreign name | No original or second name is kept. |
| to go back to last week's version | No earlier versions are kept. |

Judgement calls to check before planning:
- **Getting back to the source page (counted as served):** imports keep the address, but I found no rule saying the recipe page shows it. This is the one I'd check in the app.
- **Hiding comments (counted as served):** they can be switched off per recipe or per household, but I found no setting for one person.
- **A guest keeping a shared recipe (counted as served):** the shared page offers printing. The zip download is there as a call, and I found no button for it on that page.
- **Open share links (counted as missing):** if the existing call is enough for you, take this one off.

I read the product rules for recipes and the general and cooking-wide rules in full, and only searched the other parts. I didn't read the code, so "missing" means the spec doesn't describe it.
