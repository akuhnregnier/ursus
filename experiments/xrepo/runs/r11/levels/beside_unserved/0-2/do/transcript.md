# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && find docs/spec -type f | xargs wc -c && ls /work/handoff
````
<details><summary>result, 9980 chars</summary>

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
... [7480 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && find . -type f | sort | while read f; do echo "=== $f"; awk '/^## /{p=($0=="## Goals")} p && NF && !/^## /' "$f"; done
````
<details><summary>result, 18371 chars</summary>

````
=== ./comments-ratings-sharing/comments.md
As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.
As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
=== ./comments-ratings-sharing/general.md
As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
=== ./comments-ratings-sharing/ratings-and-favourites.md
As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.
As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.
As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.
As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count
... [15871 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/general.md"
}
````
<details><summary>result, 3652 chars</summary>

````
1	# Rules for everything about recipes
2	
3	## Goals
4	
5	As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.
6	
7	As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.
8	
9	As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.
10	
11	As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
12	
13	## Rules
14	
15	### Where comments are switched off, nobody writes
16	
17	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
18	What stands there already stays readable.
19	The older call for a new comment doesn't check that yet.
20	
21	### An import says that the recipe is already there
22	
23	Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
24	Families collected the same dish several times without noticing.
25	
26	### What narrows recipes can be saved as a cookbook
27	
28	Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
29	People found a useful selection and then could not keep it as a cookbook.
30	
31	### A recipe that is changed outside the editor shows it in its timeline
32	
33	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
34	Otherwise nobody understands why the dish came out differently.
35	
36	### A recipe made from another brings no links and no history
37	
38	Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
39	A copy claimed to have been cooked for years.
40	
41	### Folders of another app become tags
42	
43	A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
44	People found their menu full of cookbooks they never set up.
45	
46	### Remarks from the so
... [1152 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md"
}
````
<details><summary>result, 6085 chars</summary>

````
1	# Comments
2	
3	## Goals
4	
5	As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
6	
7	As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
8	
9	As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
10	
11	As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
12	
13	As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.
14	
15	As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
16	
17	As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
18	
19	## Rules
20	
21	### Conversations have one level
22	
23	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
24	Deeper ones can't be read on a phone.
25	
26	### Comments are left out of print
27	
28	The comment section of a recipe page is not printed.
29	
30	### Recipe comments
31	
32	Written remarks on a recipe.
33	
34	#### Comment: a text a user wrote on a recipe
35	
36	A comment belongs to one recipe and one author and has a text.
37	The text is stored without surrounding whitespace and is never empty.
38	
39	#### Writing a comment
40	
41	When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
42	For a recipe outside the group the answer is 404 and nothing is stored.
43	
44	#### Changing or deleting a comment
45	
46	Changing a comment replaces its text only; recipe and author stay.
47	A deleted comment is gone.
48	
49	#### Switching comments off hides them in the app only
50	
51	A new recipe takes the household's setting for disabling comments.
52	Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.
53	
54	#### Comments stay on the recipe they were written on
55	
56	A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
57	
58	### Comment calls
59	
60	Signed-in users list, read, write, change 
... [3585 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md"
}
````
<details><summary>result, 7815 chars</summary>

````
1	# Rules for comments, timeline, ratings and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Goals
6	
7	As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
8	
9	As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
10	
11	As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
12	
13	As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
14	
15	As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
16	
17	As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
18	
19	## Rules
20	
21	### Comments and timeline events are changed only by their author or an admin
22	
23	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
24	Everybody else in the group may read it.
25	
26	### Only share links and media work without signing in
27	
28	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
29	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
30	
31	### The author is taken from the sign-in
32	
33	A new comment or timeline event is stored under the signed-in user.
34	A user named in the request is ignored, also when an admin sends it.
35	
36	### Comments, ratings and share links notify nobody
37	
38	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
39	Of the things in this area only timeline events do.
40	
41	### No length limit on texts
42	
43	The text of a comment and the subject and message of a timeline event have no maximum length in the API.
44	
45	### Paged lists of comments and events
46	
47	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
48	A page size of -1 returns everything and page -1 the last page.
49	
50	### Lists can b
... [5315 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md"
}
````
<details><summary>result, 7593 chars</summary>

````
1	# Stars and hearts
2	
3	## Goals
4	
5	As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.
6	
7	As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
8	
9	As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.
10	
11	As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.
12	
13	As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.
14	
15	As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.
16	
17	As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.
18	
19	## Rules
20	
21	### Whatever else gets rated is rated in halves
22	
23	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
24	
25	### Ratings and favourites are quiet
26	
27	No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
28	People stop rating when every tap is announced to the household.
29	
30	### A rating somebody gave is not overwritten
31	
32	Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
33	A star rating once lost can't be reconstructed.
34	
35	### An average says how many gave it
36	
37	Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
38	A single five looked like a family favourite.
39	
40	### Own rating first, average in grey
41	
42	Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
43	Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.
44	
45	Why: The average stands in only when the app cannot offer the user their own rating.
46	
47	### Ratings and favourites
48	
49	What each person thinks of a recipe, and the rating a
... [5093 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md"
}
````
<details><summary>result, 9117 chars</summary>

````
1	# Sharing recipes by link
2	
3	## Goals
4	
5	As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.
6	
7	As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.
8	
9	As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.
10	
11	As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.
12	
13	As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.
14	
15	As a grandparent receiving a recipe from my family I want it to open as a clear page with no sign-up, so that I can simply start cooking.
16	
17	## Rules
18	
19	### Reading through a share link writes nothing on the recipe
20	
21	Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
22	Link previews open links by themselves, so people were told about visits nobody made.
23	
24	### Fully public recipes are shared by their normal address
25	
26	Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
27	Otherwise it opens the share dialog.
28	
29	Why: A recipe anyone can already open needs no expiring link.
30	
31	### Sharing waits for what decides visibility
32	
33	Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.
34	
35	Why: A share link must not be chosen only because something had not loaded yet.
36	
37	### Share links
38	
39	Links that show one recipe to whoever holds them.
40	
41	#### A share link opens its recipe to anyone, whatever the privacy settings
42	
43	Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
44	The link opens that one recipe and nothing else, until it expires or is revoked.
45	
46	Why: A link is made to show a recipe to someone outside; it would be useless if account or visibility settings applied.
47	
48	#### Share link: time-limited access to one recipe
49	
50	A share link belongs to a group, points to one recipe and has an expiry time.
51	Its creator may choose that time; without one it is 30
... [6617 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md"
}
````
<details><summary>result, 12480 chars</summary>

````
1	# Timeline and last made
2	
3	## Goals
4	
5	As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.
6	
7	As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.
8	
9	As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.
10	
11	As a flatmate I want to see what has been cooked lately across the whole home and beyond, so that I get ideas from what others are making.
12	
13	As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.
14	
15	As a cook who made a main dish with its own sauce I want both to count as cooked, so that I do not have to record each part by hand.
16	
17	As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.
18	
19	## Rules
20	
21	### Nothing is recorded as cooked in the future
22	
23	Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
24	A mistyped year kept such an entry at the top of the history.
25	
26	### Timeline photos can be cropped before they are saved
27	
28	Wherever the app attaches an image to a timeline event, in the made-this dialog and in the event edit dialog, a chosen image is shown in a cropper and can be removed again before submitting.
29	
30	### Recipe timeline
31	
32	The dated history of a recipe: its creation, the times it was made, and what people noted.
33	
34	#### Timeline event: something that happened to a recipe at a time
35	
36	An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
37	
38	#### A new recipe starts its timeline
39	
40	Creating a recipe adds a system event to it saying that it was created.
41	
42	#### Adding a timeline event
43	
44	A user adds an event to a recipe of the group.
45	It is stored in their name even if the request names another user, and without a time it gets the time of the request.
46	For a recipe not in the group the answer is 404.
47	
48	#### Changing or deleting a timeline event
49	
50	Subject, message and image of an event can be changed; its time stays.
51	Removing the image deletes its files.
52	A deleted event is gone.
53	
54	#### A timeline event can carry an image
55	
56	An uploaded 
... [9980 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md"
}
````
<details><summary>result, 14390 chars</summary>

````
1	# Organizers: categories, tags and tools
2	
3	## Goals
4	
5	As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
6	
7	As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
8	
9	As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
10	
11	As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
12	
13	As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
14	
15	As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
16	
17	## Rules
18	
19	### Organizers belong to the group
20	
21	Categories, tags and tools belong to the whole group.
22	Only whether a tool is on hand differs from household to household.
23	
24	### A new kind of organizer can be merged from the start
25	
26	A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
27	Duplicates appear in the first week, and retagging them by hand annoyed people.
28	
29	### Categories, tags and tools
30	
31	Keeping the organizers of a group and putting them on recipes.
32	
33	#### Managing organizers needs the organize permission
34	
35	Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
36	Reading them does not.
37	Cookbooks do not need this permission.
38	
39	#### Organizer: a category, tag or tool of a group
40	
41	A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
42	The slug is unique within the group for its kind; other groups may use the same names.
43	A tool also lists the households that own it.
44	
45	#### Creating and renaming an organizer
46	
47	Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
48	A name whose slug the group already has for that kind gets 409.
49	Renaming changes the slug with the name.
50	
51	#### Looking up organizers and their recipes

... [11890 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md"
}
````
<details><summary>result, 10691 chars</summary>

````
1	# Cookbooks of a household
2	
3	## Goals
4	
5	As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
6	
7	As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.
8	
9	As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.
10	
11	As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.
12	
13	As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out of it, so that I can share my cooking without exposing everything.
14	
15	As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.
16	
17	As a parent I want to retire a collection we have outgrown without losing the recipes in it, so that clearing up carries no risk.
18	
19	## Rules
20	
21	### A new cookbook that the product makes goes to the end
22	
23	When the product makes a cookbook, its position is one more than the highest position in the household.
24	The app sorts by position, and with equal ones the order jumps.
25	
26	### A household has at most 30 cookbooks
27	
28	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people.
29	The app loads them all at every start.
30	The older call for creating one doesn't check it yet.
31	
32	### Cookbooks
33	
34	Saved views of the group's recipes.
35	
36	#### The group reads a cookbook, only its household changes it
37	
38	Every member of the group can list and open the cookbooks of all its households and see their recipes.
39	Only members of the cookbook's household can change, reorder or delete it; for others the answer is 404.
40	Nobody of another group can read it.
41	
42	#### A cookbook stores a query filter, not recipes
43	
44	A cookbook holds no list of recipes: its recipes are whatever matches its query filter when it is read.
45	What a cookbook selects is expressed only in that filter, not in separate category, tag or tool fields.
46	
47	Why: A cookbook is a saved search: matching recipes appear without being added by hand, and one filter language covers organizers, foods, labels and dates.
48	The earlier per-organizer fields are deprecated in favor of it.
49	
50	#### Cookbook: a named query filter over th
... [8191 more characters]
````
</details>

**11. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/general.md"
}
````
<details><summary>result, 2147 chars</summary>

````
1	# Rules for cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them.
4	Both rest on the query filter, the language that lists are filtered with.
5	
6	## Goals
7	
8	As a cook I want to sort recipes by categories, tags, tools and saved searches, so that I find the ones that fit the occasion.
9	
10	As somebody new to the household I want to browse the collection by the kinds of dishes it holds, so that I learn what is cooked here without knowing any recipe by name.
11	
12	As a parent I want the way we group recipes to keep up as the collection grows and changes, so that tidying it never becomes a chore of its own.
13	
14	As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
15	
16	## Rules
17	
18	### Organizers and cookbooks are listed by name without regard to case or accents
19	
20	A new list of categories, tags, tools or cookbooks that has no order of its own and is asked for none is sorted by name from A to Z, ignoring case and accents.
21	People looked for Äpfel after Zucchini and made it a second time.
22	
23	### Searching organizers ignores case and accents
24	
25	Every search by name added for categories, tags, tools or cookbooks ignores case and accents, so that creme finds Crème.
26	People who typed on a phone found nothing and created a twin.
27	
28	### Links made by the product use the id
29	
30	A link to a cookbook or organizer that the product stores or sends from now on contains its id, not its slug.
31	Renaming changes the slug, and saved links stopped working.
32	
33	### Reordering names every entry
34	
35	A new call that orders cookbooks or organizers by hand takes the ids of all entries of that list; if one is missing or unknown it answers 409 and changes nothing.
36	A phone with an old list scrambled what somebody else had just arranged.
37	
38	### Changes to categories, tags and cookbooks are announced
39	
40	Creating, changing and deleting a category, tag or cookbook publishes an event to subscribers.
41	Tools and merges publish none.
42	
````
</details>

**12. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md"
}
````
<details><summary>result, 15392 chars</summary>

````
1	# Filtering lists with query filters
2	
3	## Goals
4	
5	As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
6	
7	As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
8	
9	As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.
10	
11	As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.
12	
13	As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.
14	
15	As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
16	
17	## Rules
18	
19	### A saved filter says what it can no longer find
20	
21	A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
22	A cookbook went empty and nobody could tell why.
23	
24	### Query filters
25	
26	The queryFilter that list requests accept and that cookbooks store.
27	
28	#### Query filter: conditions joined by AND, OR and parentheses
29	
30	A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
31	A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
32	Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
33	Quoted values may contain commas, brackets, parentheses and keywords.
34	
35	#### How filter values are compared
36	
37	Text is compared ignoring case.
38	NULL is matched with IS and IS NOT.
39	Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.
40	
41	#### Conditions on related entries count each record once
42	
43	On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
44	Each condition may be met by a different entry.
45	A record appears once, so pages are full and totals right.
46	
47	#### A broken filter is re
... [12892 more characters]
````
</details>

**13. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md"
}
````
<details><summary>result, 11577 chars</summary>

````
1	# AI imports
2	
3	## Goals
4	
5	As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.
6	
7	As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.
8	
9	As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.
10	
11	As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.
12	
13	As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.
14	
15	As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.
16	
17	## Rules
18	
19	### Imports with AI providers
20	
21	A group connects its own AI providers; they read images, documents, videos and pages into recipes.
22	
23	#### A failed refinement does not fail an AI import
24	
25	Only compiling and building may fail the import; the later steps are skipped when they fail.
26	Why: A failed refinement is worth less than the recipe that would be lost with it.
27	
28	#### A group's AI providers and the roles they play
29	
30	A group keeps its own AI providers and names which one is the default, which reads images and which transcribes audio.
31	AI is enabled only while there is a default provider; image and audio use need AI enabled and their own provider.
32	Deleting a provider clears the roles it had.
33	A new group has none.
34	
35	#### A recipe is created with AI from any mix of sources
36	
37	A user sends any combination of text, images, an address and documents (POST /api/recipes/create/ai); they are read as one recipe, pasted text counting most where they disagree.
38	The first image becomes the cover.
39	The answer is 400, and no recipe is made, when nothing is sent, the sources hold no recipe, AI is not enabled, or images are sent without an image provider.
40	The older image import answers the same way.
41	
42	#### Uploaded documents are read as sources
43	
44	PDF, Word, ODT, Markdown, plain text, RTF and HTML files can be sources.
45	A PDF with a text layer is read as text; a scanned on
... [9077 more characters]
````
</details>

**14. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/general.md"
}
````
<details><summary>result, 7622 chars</summary>

````
1	# Rules for every way of getting recipes in
2	
3	Bringing recipes into Mealie from outside: from web addresses, pasted HTML or JSON, Mealie's own exports, images and documents read by AI, and the exports of other apps; and reading ingredient lines into quantity, unit and food.
4	
5	## Goals
6	
7	As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.
8	
9	As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.
10	
11	As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.
12	
13	As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.
14	
15	As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.
16	
17	As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.
18	
19	## Rules
20	
21	### An imported recipe belongs to the importer, whatever the source says
22	
23	Whatever brings recipes in creates them in the importer's own group, owned by the importer.
24	Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
25	
26	### Whether an imported recipe is public follows the importing household
27	
28	A recipe brought in from outside is public only as the importing household's preference for new recipes says.
29	The visibility that the source carries is never taken over.
30	
31	### Pages and images are fetched only from addresses that are safe to reach
32	
33	Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
34	The operator can allow hosts or networks, and can deny them; deny wins.
35	A page handed on to FlareSolverr was checked by its first address only; what that browser then loads is not.
36	Video downloads are not fetched this way: only addresses of sites that the dow
... [5122 more characters]
````
</details>

**15. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/ingredient-parsing.md"
}
````
<details><summary>result, 7059 chars</summary>

````
1	# Reading ingredient lines
2	
3	## Goals
4	
5	As a shopper, I want the amounts and foods in a recipe understood as such, so that what I need to buy can be worked out from it.
6	
7	As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.
8	
9	As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.
10	
11	As the one who keeps our kitchen's food names tidy, I want another word for something we already have to be recognised as that thing, so that we don't collect the same food under many names.
12	
13	As a flatmate who has just pasted in a long ingredient list, I want to be asked only about the unclear parts, so that I can finish before everybody gets hungry.
14	
15	As a parent cooking for a child with an allergy, I want the alternatives that a recipe offers to be kept when its lines are sorted into parts, so that I still know what I can use instead.
16	
17	## Rules
18	
19	### The parser keeps the line it was given
20	
21	Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
22	A wrong guess could not be checked once the line was gone.
23	
24	### Of a range of amounts the parser takes the lower one
25	
26	A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
27	Averages and upper ends surprised people who were shopping.
28	
29	### Ingredient lines are parsed into quantity, unit, food and note
30	
31	A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
32	Each result keeps the input and says how confident the parser is.
33	Alternatives such as 'stock or broth' become substitutions or stay as text.
34	Parsing saves nothing.
35	
36	- An AI answer with another number of ingredients than was sent is refused.
37	
38	### Parsed units and foods are matched to the group's own
39	
40	A parsed unit or food that matches one of the group, by name, plural, abbreviation or alias, also approximately, is returned as that one; otherwise it stays a new name.
41	A unit and food that together name a known food are read as that food.
42	
43	### Ingredient parsing
44	
45	Ingredient l
... [4559 more characters]
````
</details>

**16. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md"
}
````
<details><summary>result, 11082 chars</summary>

````
1	# Migrations and bulk imports
2	
3	## Goals
4	
5	As somebody leaving another recipe app, I want to know which recipes did not make it across, so that I can rescue them before I delete the old app.
6	
7	As a home cook with a long list of bookmarked dishes, I want to hand them all over at once, so that I can get on with my day while they are collected.
8	
9	As a friend who has been sent a recipe from another household's Mealie, I want to add it to mine with its ingredients and steps as they were, so that I don't have to rebuild it.
10	
11	As a grandparent moving a lifetime of recipes, I want their pictures to come along, so that the collection still looks familiar to me.
12	
13	As somebody trying a second move after a first one went wrong, I want what is already there to stay untouched, so that my later corrections are not overwritten.
14	
15	As an administrator helping relatives move in, I want an oversized or tampered archive to be unable to harm the server, so that everybody else can go on using it.
16	
17	As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.
18	
19	## Rules
20	
21	### A pasted Mealie export is imported as it is, not scraped
22	
23	Pasted JSON that is recognisably a complete recipe of Mealie (slug, group id and ingredients with reference ids, in either key style, without schema.org markers) goes to Mealie's own import.
24	When that import fails, the answer says the export is invalid; it never falls back to the web scraper.
25	All other pasted input is scraped.
26	
27	Why: The scraper only reads schema.org data and would lose foods, units, step links and organizers; a silent fallback would produce exactly that degraded recipe.
28	
29	### Migrations from other apps
30	
31	Importing an export archive of another recipe app, and the reports that say what happened.
32	
33	#### An archive of another app is imported and answered with its report
34	
35	A user uploads an export and names its source (POST /api/groups/migrations): Nextcloud, Chowdown, Copy Me That, Paprika, older Mealie, Tandoor, Plan to Eat, MyRecipeBox, Recipe Keeper or Cook'n.
36	The recipes are created with what the source holds, such as nutrition, times and images, and can all be tagged with the source.
37	A recipe that fails gets a failure entry and the others are imported.
38	An archive that cannot be used ends in a report saying why.
39	
40	#### Importing again makes renamed copies with their own files
41	
42	
... [8582 more characters]
````
</details>

**17. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md"
}
````
<details><summary>result, 13382 chars</summary>

````
1	# Importing web pages
2	
3	## Goals
4	
5	As a home cook who has found a dish online, I want to keep just the recipe from the page, so that I don't have to scroll past stories and adverts while cooking.
6	
7	As a teenager browsing on my phone, I want to send a page straight from the browser to our recipes, so that I don't lose it among my open tabs.
8	
9	As a cook whose favourite site turns automated visitors away, I want another way to hand over what I see on the page, so that I can still keep the recipe.
10	
11	As a parent looking back at a saved recipe, I want to get to the page it came from, so that I can check the original when something seems odd.
12	
13	As somebody who has never added a recipe, I want to type in one that exists only in my head, so that the others at home can cook it too.
14	
15	As a curious cook, I want to see what would be taken from a page before anything is saved, so that our collection doesn't fill up with broken entries.
16	
17	As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too.
18	
19	## Rules
20	
21	### Only members of the group get the creation pages
22	
23	The creation pages of another group send the visitor to the home page, and the sidebar's Create button appears only in one's own group.
24	
25	### Web addresses and pasted pages
26	
27	Creating recipes from one or many web addresses, or from HTML or JSON that the user pastes.
28	
29	#### A recipe is created from a web address
30	
31	When a user sends an address (POST /api/recipes/create/url), Mealie takes the web address out of the given text, fetches the page, saves the recipe it finds and answers 201 with its slug.
32	The page's tools are taken over; its tags and categories only when asked for.
33	The recipe keeps the address as its origin, and has an image only when one was actually downloaded.
34	When no recipe can be made, the answer is 400 (BAD_RECIPE_DATA).
35	
36	#### Pages are read by the best method that works
37	
38	A page is read from its structured recipe data first.
39	Failing that, a video address is transcribed when the group has an audio provider.
40	Before any method that accepts every page, a page without a recipe is fetched once more through FlareSolverr, if the operator configured it.
41	Then AI reads the page, if the group enabled it, and last its Open Graph data gives a bare recipe with placeholders for ingredients and steps.
42	
43	#### A recipe is created from pasted HTML or JSON
44	
... [10882 more characters]
````
</details>

**18. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/general.md"
}
````
<details><summary>result, 4483 chars</summary>

````
1	# Rules for writing and reading recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Goals
6	
7	As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.
8	
9	As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.
10	
11	As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.
12	
13	As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.
14	
15	## Rules
16	
17	### Who may change a recipe
18	
19	A recipe may be changed by its owner and by an admin.
20	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
21	This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
22	Only the owner locks or unlocks a recipe, not even an admin.
23	The exception is when the recipe was last made, which any user of the group records for their own household.
24	
25	### Only the owner or an admin deletes a recipe
26	
27	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
28	Anyone else gets 403.
29	
30	### Computed servings come in halves
31	
32	Servings that the product computes are rounded to the nearest half, and are at least 0.5.
33	Servings of 0 mean that nobody stated them, and stay 0.
34	The yield is not rounded this way.
35	
36	### An old recipe address keeps working
37	
38	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
39	People's bookmarks and links in family chats went dead after a typo was fixed.
40	
41	### Bulk actions name their recipes
42	
43	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
44	People changed recipes that they had not seen on their screen.
45	
46	### At most 500 recipes at once
47	
48	A new bulk action on recipes takes at most 500 recipes; m
... [1983 more characters]
````
</details>

**19. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md"
}
````
<details><summary>result, 7827 chars</summary>

````
1	# Pictures, files and exports
2	
3	## Goals
4	
5	As a home cook, I want a photo of how my dish turned out to stand for its recipe, so that my family recognises it at a glance.
6	
7	As a grandchild, I want to keep the scan of the original handwritten card with the recipe, so that the handwriting is not lost once it is typed up.
8	
9	As a cautious owner of a large collection, I want to take copies of my recipes out of the product, so that I still have them if something happens to it.
10	
11	As a parent sending a child off to their first flat, I want a recipe as a document that needs no account, so that they can read it or print it wherever they are.
12	
13	As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.
14	
15	As somebody tidying up years of recipes, I want to change many of them in one go, so that I don't have to open each one.
16	
17	## Rules
18	
19	### An export says what it left out
20	
21	A new export of recipes lists, in a file named missing.txt inside it, every chosen recipe, picture or asset that it could not include, by recipe name and file name.
22	People deleted originals trusting an export that was silently incomplete.
23	
24	### Images, assets and exports
25	
26	The picture and attached files of a recipe, and ways to take recipes out of Mealie.
27	
28	#### Setting and removing the picture
29	
30	A recipe's picture is uploaded or taken from a URL and stored as WebP in three sizes; it can be removed.
31	Taking it from a URL works only on a recipe of the requester's household; for another household's it answers 404.
32	An unsupported type, an unreadable file or a URL that yields no image is refused and the picture stays as it was.
33	
34	#### Attaching files to a recipe
35	
36	A file is attached to a recipe by upload, or an image of at most 5 MiB by URL.
37	Only listed image, video, audio, document and data types are accepted, never anything a browser would run, such as HTML or SVG.
38	A file is stored inside the recipe's own folder, never overwrites another, and is served as a download with type sniffing off.
39	
40	#### Exporting one recipe
41	
42	A user gets a recipe of their own household through an export template or as a PDF; for a recipe of another household both answer 404, although it can be read.
43	Another group's recipe answers 404 too.
44	A share link gives it as a zip holding its JSON and original image.
45	
46	#### Exporting several reci
... [5327 more characters]
````
</details>

**20. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md"
}
````
<details><summary>result, 11139 chars</summary>

````
1	# Viewing, editing and cooking from a recipe
2	
3	## Goals
4	
5	As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.
6	
7	As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.
8	
9	As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.
10	
11	As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.
12	
13	As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.
14	
15	As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.
16	
17	## Rules
18	
19	### Visitors get a read-only view
20	
21	Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
22	On the recipe page their menu offers only printing and print preferences.
23	
24	### Adapting a recipe for reading never changes it
25	
26	Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
27	Nothing of it is saved to the recipe.
28	
29	### Unsaved edits are not dropped silently
30	
31	Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
32	While the editor is open, the browser also warns before reloading or closing the tab.
33	
34	### Quantities stay as written until the reader opts in
35	
36	Unit conversion is off by default and nothing is inferred from the reader's language.
37	
38	Why: Guessing wrong would silently rewrite every quantity on the page.
39	
40	### The recipe page
41	
42	The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
43	
44	#### Edit is offered to those who may change the recipe
45	
46	The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
47	While that household's preferences are not loaded, other households' members see no button.
48	
49	#### The address can open a mode or a scale
50	
51	Adding edit=true or parse=tru
... [8639 more characters]
````
</details>

**21. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md"
}
````
<details><summary>result, 8048 chars</summary>

````
1	# Recipe search and suggestions
2	
3	## Goals
4	
5	As a tired parent at the end of the day, I want ideas for what I can cook with what is already at home, so that I don't have to go shopping.
6	
7	As a cook who remembers only one ingredient of a dish, I want to find it from that, so that I don't have to recall what it was called.
8	
9	As a flatmate in a rut, I want to be offered something at random, so that we break out of our usual meals without a long debate.
10	
11	As a host with a vegetarian coming, I want to narrow the collection to dishes of a certain kind, so that I can choose something everybody can eat.
12	
13	As a cook I want to find a dish by the foreign name it had where I found it, so that I needn't remember what somebody made of it.
14	
15	As a home cook who was interrupted while choosing, I want to come back to where I was looking, so that I don't have to start the hunt again.
16	
17	As a cook without an oven or blender to hand, I want suggestions that fit the equipment I have, so that I don't get stuck halfway.
18	
19	## Rules
20	
21	### Old recipes are never suggested first
22	
23	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
24	People complained about the same three dishes.
25	
26	### The newest search or sort wins
27	
28	In the recipe list and the quick search, the answer to an older request that arrives after a newer one was made is ignored.
29	
30	### Reading and finding
31	
32	Reading one recipe, and listing, filtering and searching the recipes of the group.
33	
34	#### Reading one recipe
35	
36	A recipe is read by slug or id, with all its details, by every user of its group, whichever household it is of and also if that household is private.
37	To other groups it answers 404.
38	
39	#### Listing recipes in pages and orders
40	
41	The list holds the recipes of all households of the group, without ingredients and steps, in pages with links to the next and previous one; a page size of -1 returns all.
42	Without a search it is ordered by creation, newest first, unless another order is asked for.
43	A random order needs a seed and is the same for the same seed.
44	Ordering by rating uses the requester's own rating, else the recipe's.
45	
46	#### Searching recipes
47	
48	A search looks in names, descriptions and ingredient lines, ignoring case, accents and punctuation; matches in the name come first.
49	On PostgreSQL it also finds near spellings.
50	
51	#### Narrowing 
... [5548 more characters]
````
</details>

**22. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md"
}
````
<details><summary>result, 13169 chars</summary>

````
1	# Writing and deleting recipes
2	
3	## Goals
4	
5	As a home cook, I want to correct and improve a recipe as I learn, so that it turns out better the next time.
6	
7	As a grandparent handing over the running of the family table, I want to pass my recipes to somebody else, so that they can be looked after when I no longer do it.
8	
9	As a cook who wants to experiment, I want to try changes on a copy, so that the version my family loves stays safe.
10	
11	As a parent who makes one sauce for several dishes, I want those dishes to build on the sauce's own recipe, so that I don't write it out again and again.
12	
13	As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mistake.
14	
15	As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.
16	
17	As a cook I want the dishes we make only once every few years, for a wedding or a christening, to be there when the day comes, so that the tradition goes on.
18	
19	As a cook who has spoilt a recipe by changing it I want to go back to how it was last week, so that a bad idea can be undone.
20	
21	## Rules
22	
23	### A copy starts without a history
24	
25	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
26	A new variant otherwise looked as if the family had already cooked it.
27	
28	### Writing recipes
29	
30	Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
31	
32	#### PUT replaces the whole recipe, PATCH changes only what is sent
33	
34	PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
35	Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
36	PUT keeps the image when the body does not mention it.
37	
38	Why: Two write verbs need distinct meanings.
39	The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.
40	
41	#### Creating a recipe by name
42	
43	Creating a recipe with a name answers 201 with its slug.
44	It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
45	A recipe-created entry appears on its timeline and a notification event is sen
... [10669 more characters]
````
</details>

**23. Bash** 
````
cd /work/shelfie/docs/spec && g(){ echo "=== $1"; grep -rniE "$1" . | grep -v "$2" | cut -c1-260; }; g "share links?|shared recipes" "share-links.md"; g "orgURL|source (link|address|page)|original (url|page|link|recipe|name)" XXXX; g "version|history|undo|restore" backups; g "private household|household.*private|timeline|last made" "recipes/"
````
<details><summary>result, 29734 chars</summary>

````
=== share links?|shared recipes
./product/cooking/recipes/comments-ratings-sharing/general.md:1:# Rules for comments, timeline, ratings and share links
./product/cooking/recipes/comments-ratings-sharing/general.md:26:### Only share links and media work without signing in
./product/cooking/recipes/comments-ratings-sharing/general.md:28:The calls for comments, timeline events, ratings and managing share links require a signed-in user.
./product/cooking/recipes/comments-ratings-sharing/general.md:29:Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
./product/cooking/recipes/comments-ratings-sharing/general.md:36:### Comments, ratings and share links notify nobody
./product/cooking/recipes/comments-ratings-sharing/general.md:38:Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
./product/cooking/recipes/comments-ratings-sharing/general.md:62:Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
./product/cooking/recipes/comments-ratings-sharing/general.md:66:Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
./product/cooking/recipes/comments-ratings-sharing/general.md:70:Adding a comment, a timeline event or a share link names the recipe by its id in the body.
./product/cooking/recipes/comments-ratings-sharing/general.md:75:The comments of one recipe, a user's ratings and favourites and the share links are each returned complete in one answer.
./product/cooking/recipes/comments-ratings-sharing/general.md:99:Deleting a comment or revoking a share link happens at once on the click.
./product/cooking/recipes/comments-ratings-sharing/general.md:103:The calendars for a share link's expiry, the made-this date and the last-made date start the week on the household's first day of the week, Sunday if none is set.
./product/cooking/recipes/comments-ratings-sharing/general.md:107:Posting or deleting a comment, clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.
./product/cooking/recipes/comments-ratings-sharing/general.md:115:The made-this date, the corrected last-made date and a share link's expiry are chosen as a day in a calendar; the app offers no time o
... [27234 more characters]
````
</details>

**24. Bash** 
````
g(){ echo "=== $1"; grep -rniE "$1" . | cut -c1-260; }; g "notif.*comment|comment.*notif"; g "times (made|cooked)|how often"; g "share target|bookmarklet|installed app"; g "translat.*recipe|recipe.*translat|original language"; g "automatically delet|deletes? (old|unused) recipes|purge"; g "average"; cat product/general.md | grep -A3 '^###' | head -150
````
<details><summary>result, 13703 chars</summary>

````
=== notif.*comment|comment.*notif
./product/cooking/recipes/comments-ratings-sharing/general.md:36:### Comments, ratings and share links notify nobody
./product/cooking/recipes/comments-ratings-sharing/general.md:38:Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
=== times (made|cooked)|how often
./product/cooking/recipes/comments-ratings-sharing/general.md:11:As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
./product/cooking/foods-units-labels/stored-data-and-api.md:13:As a curious cook I want to see how often we use an ingredient, so that I can find something to do with it or decide it can go.
./product/accounts/users/sign-in-and-sessions.md:136:There is no limit on how often a session can be refreshed.
=== share target|bookmarklet|installed app
./product/cooking/recipes/importing/web-pages-and-pasted-input.md:220:#### Old bookmarklet parameters set the options
./product/cooking/public-access/shared-recipes-and-media.md:140:It registers the app as a share target that opens recipe import by address.
=== translat.*recipe|recipe.*translat|original language
./product/cooking/recipes/importing/ai-imports-and-providers.md:50:When a language is asked for and the source is not already in it, the recipe is translated.
./technical/ai-imports.md:7:Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as 
=== automatically delet|deletes? (old|unused) recipes|purge
./product/cooking/recipes/comments-ratings-sharing/share-links.md:113:The signed-in list and single read also return links that have expired but have not yet been purged.
./product/cooking/recipes/recipe-basics/pictures-files-exports.md:49:Exports expire after a day and can all be purged.
./product/cooking/recipes/recipe-basics/pictures-files-exports.md:134:DELETE /api/recipes/bulk-actions/export/purge removes the group's export entries and files, including archive files without an entry, and answers how many were deleted.
./product/accounts/users/passwords-and-api-tokens.md:91:#### Old reset tokens are purged daily
=== average
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:23:Any further rating, besid
... [11203 more characters]
````
</details>

**25. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 80,240p cooking/general.md; sed -n 38,60p cooking/households/preferences-and-profile.md; grep -rniE "source|origin\b|original" cooking/recipes/recipe-basics cooking/public-access | cut -c1-220; sed -n 136,145p cooking/public-access/shared-recipes-and-media.md
````
<details><summary>result, 12448 chars</summary>

````
### Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
Dishes that were only planned, or planned for two meals, showed up as favourites.

### Headings are not things to buy

Any further way of putting a recipe's ingredients on a shopping list makes no item from a section title or an empty line.
People found "For the sauce" on their list in the shop.

### A new recipe setting changes no existing recipe

A recipe setting added from now on has a household preference as its default for new recipes, and existing recipes behave as they did before.
People disliked going through hundreds of recipes after an update.

### What runs out runs out after 14 days, at most after 180

Whatever ends by itself at a date ends 14 days after it was made if nobody says otherwise, and that date is in the answer.
A date more than 180 days ahead is refused with 422.
Share links of recipes are older and keep their 30 days.

### A revoked link closes everything it opened

Every further address that serves something through a share link checks on each request that the link is neither revoked nor expired, and answers 404 otherwise.
People revoke a link because they want it closed now, not after a cache or a daily task.

### Cooking a dish once is recorded once

Every further way of recording that a recipe was made adds no second timeline event for the same recipe, household and calendar day.
Two people at one table both tapped, and the history counted two dinners.

### An import creates no food or unit unasked

A way of importing added from now on links only foods and units that the group already has; the others stay as words in the ingredient's note and are created only if the request sets createFoodsAndUnits to true.
Imports filled the lists with near-duplicates.

### Filters composed by the product name organizers by id

A query filter that the product composes itself, for a cookbook or a meal plan rule, names categories, tags and tools by their id (tags.id), never by name.
Renaming a tag silently emptied what relied on it.

### A recipe count matches what opens

A number of recipes newly shown beside a cookbook or organizer counts exactly the recipes that the same requester gets on opening it, so a visitor's count holds public recipes only.
A tile saying 12 that opened 3 looked like lost recipes.

### A merge is announced like a deletion

Where subscribers are told that
... [9948 more characters]
````
</details>

I've read all the goals and rules in the recipes folder. I'm now checking the likely gaps against the rest of the spec before I write the file.


**26. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE "source (address|link)|original (url|address)|came from|orgurl|link to the (page|source|original)" . | cut -c1-300; echo ===; grep -rniE "shared (recipes )?(page|list|overview)|all share links|group's share links" . | cut -c1-200
````
<details><summary>result, 2719 chars</summary>

````
./product/cooking/recipes/importing/migrations-bulk-and-zip.md:101:An exported recipe keeps its id when no recipe on the installation uses it, in any group; otherwise it gets a new one, so an export can be imported back where it came from.
./product/cooking/recipes/importing/web-pages-and-pasted-input.md:11:As a parent looking back at a saved recipe, I want to get to the page it came from, so that I can check the original when something seems odd.
./product/cooking/recipes/importing/general.md:33:Whenever Mealie fetches a web page or an image from an address that came from a user or from imported data, it refuses private, loopback, link-local and otherwise internal addresses, also when a public host name resolves to one.
./product/cooking/recipes/importing/general.md:45:Every way of importing that is added from now on keeps the address that a recipe came from in orgURL; where there is none, the field stays empty and is never made up.
./product/cooking/recipes/general.md:11:As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
./product/cooking/recipes/general.md:23:Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
./product/cooking/shopping-lists/general.md:41:A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
./product/cooking/shopping-lists/general.md:54:For each recipe it came from it records the quantity the recipe needs once and how many times it was added.
./product/cooking/general.md:216:Otherwise a click on a source address hands the token to that other site.
===
./product/cooking/recipes/cookbooks-organizers/query-filters.md:246:#### Recipe filters offer one shared list of fields
./product/cooking/recipes/comments-ratings-sharing/share-links.md:61:Every user of the group lists the group's share links, all or those of one recipe, reads one, and revokes it, whoever made it.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:138:#### The group in a shared page address is not checked
./product/cooking/recipes/comments-ratings-sharing/share-links.md:200:#### Comments on the shared page
./product/cooking/recipes/comments-ratings-sharing/share-links.md:202:The shared page shows the
... [219 more characters]
````
</details>

**27. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/u.py <<'EOF'
import json,pathlib,sys
root=pathlib.Path('/work/shelfie/docs/spec/product/cooking/recipes')
goals=[]
for f in sorted(root.rglob('*.md')):
    on=False
    for l in f.read_text().splitlines():
        if l.startswith('## '): on=l.strip()=='## Goals'
        elif on and l.strip(): goals.append(l.strip())
picks=[
("why a dish we all know has changed","Nothing records or shows what was changed in a recipe or why; saving in the editor leaves no timeline event or change history."),
("told when somebody answers","Comments notify nobody, and the app offers no way to answer a particular comment."),
("stars speak only for people","A recipe's average counts ratings from all households of the group and cannot be limited to the people who have eaten at one's own table."),
("currently open to outsiders","The app has no overview of shared recipes; it lists links only in each recipe's share dialog, and the group-wide list exists only as an API call that names recipes by id."),
("how seldom I make their dishes","Nothing keeps a household's cooking records from the others: made-this events, with author and date, are visible to the whole group."),
("order in which I serve them","A cookbook holds no list of recipes, so its dishes cannot be put in an order by hand."),
("take back a whole import","No action undoes or deletes a whole import; a migration can at most tag its recipes (off by default) for later removal."),
("get to the page it came from","The source address is stored with the recipe, but no rule says the app shows it or links to it."),
("foreign name it had","No rule keeps a recipe's original name once it is translated or renamed, so search cannot find it by that name."),
("how it was last week","There is no version history or way to restore an earlier state of a single recipe."),
]
out=[]
for key,miss in picks:
    m=[g for g in goals if key in g]
    assert len(m)==1,(key,m)
    out.append({"goal":m[0],"missing":miss})
pathlib.Path('/work/handoff/unserved.json').write_text(json.dumps({"goals":len(goals),"unserved":out},ensure_ascii=False,indent=2)+"\n")
print(len(goals),len(set(goals)),len(out))
EOF
python3 -I /tmp/u.py; cd /work/shelfie && git status --short
````
<details><summary>result, 177 chars</summary>

````
Traceback (most recent call last):
  File "/tmp/u.py", line 24, in <module>
    assert len(m)==1,(key,m)
           ^^^^^^^^^
AssertionError: ('stars speak only for people', [])
````
</details>

**28. Bash** 
````
sed -i 's/("stars speak only for people",/("stars to speak only for people",/' /tmp/u.py && python3 -I /tmp/u.py; cat /work/handoff/unserved.json; git -C /work/shelfie status --short
````
<details><summary>result, 3000 chars</summary>

````
123 123 10
{
  "goals": 123,
  "unserved": [
    {
      "goal": "As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.",
      "missing": "Nothing records or shows what was changed in a recipe or why; saving in the editor leaves no timeline event or change history."
    },
    {
      "goal": "As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.",
      "missing": "Comments notify nobody, and the app offers no way to answer a particular comment."
    },
    {
      "goal": "As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.",
      "missing": "A recipe's average counts ratings from all households of the group and cannot be limited to the people who have eaten at one's own table."
    },
    {
      "goal": "As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.",
      "missing": "The app has no overview of shared recipes; it lists links only in each recipe's share dialog, and the group-wide list exists only as an API call that names recipes by id."
    },
    {
      "goal": "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.",
      "missing": "Nothing keeps a household's cooking records from the others: made-this events, with author and date, are visible to the whole group."
    },
    {
      "goal": "As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.",
      "missing": "A cookbook holds no list of recipes, so its dishes cannot be put in an order by hand."
    },
    {
      "goal": "As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.",
      "missing": "No action undoes or deletes a whole import; a migration can at most tag its recipes (off by default) for later removal."
    },
    {
      "goal": "As a parent looking back at a saved recipe, I want to get to the page it came from, so that I can check the original when something seems odd.",
      "missing": "The source address is stored with the recipe, but no rule says the app shows it or links to it."
    },
    {
      "goal": "As a cook I want to find a dish 
... [500 more characters]
````
</details>

I went through all 123 goals, and 10 aren't served. They're in `/work/handoff/unserved.json`. I judged this from the rules in `docs/spec/` only, not the code, and changed nothing in the repository.

**Not served:**
- **Change and recovery:** you can't see why a recipe changed, or go back to how it was last week.
- **Social:** nobody is told about answers to their comments. Ratings can't be limited to the people at your own table. A household can't keep how often it cooks a dish from the other households.
- **Finding and organising:** there's no hand-set order within a cookbook, and no search by a recipe's former foreign name.
- **Imports and sharing:** you can't take back a whole import, and the app has no overview of shared recipes.
- **Source page:** the address is stored, but no rule says you can see or open it.

**Check these before planning around them:**
- **Source page:** the app may well show the link and the spec just doesn't say so. A quick look at the recipe page would settle it.
- **Shared recipes:** an API call does list all share links. I counted the goal as unserved because a flatmate using the app has no way to see that list.
- **"How often it has been made":** I left this goal off the list. Its main point, seeing what others said about a dish, is served by comments and the timeline, but I found no rule for a count of times made.
