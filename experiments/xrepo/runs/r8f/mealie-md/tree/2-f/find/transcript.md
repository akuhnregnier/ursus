# 2-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R; wc -c $(find . -type f); grep -rh '^#' . 
````
<details><summary>result, 2180 chars</summary>

````
<persisted-output>
Output too large (88.2KB). Full output saved to: /root/.claude/projects/-work-mealie/ded52178-a3cf-4eb2-9f7f-194e793dbd9e/tool-results/bntx807dm.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find . -type f | xargs wc -c
````
<details><summary>result, 6565 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [4065 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 20757 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [18257 more characters]
````
</details>

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/general.md"
}
````

**5. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/general.md"
}
````
<details><summary>result, 18591 chars</summary>

````
1	# Rules for cooking: recipes, meals and households
2	
3	## Members change and remove what they entered themselves
4	
5	In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
6	Otherwise the answer is 403.
7	Shopping list items are the exception, there everybody may do everything.
8	
9	## Integration and rule lists are paged, newest first
10	
11	The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.
12	
13	## A bad list query is refused
14	
15	These paged lists accept a query filter and an order.
16	A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.
17	
18	## Another household's item does not exist
19	
20	Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.
21	
22	## A change replaces the whole object
23	
24	PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
25	A notifier's address is the exception and is kept.
26	
27	## Some household reads need no permission
28	
29	Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.
30	
31	## Editors save on a button
32	
33	Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
34	Member permissions are the exception and save on the click.
35	
36	## Most changes are confirmed only by the screen
37	
38	Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
39	Only the household preferences report the result of saving.
40	
41	## Lists follow the server after a change
42	
43	After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.
44	
45	## A change never moves an item to another household
46	
47	Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.
48	
49	Why: A
... [16091 more characters]
````
</details>
<details><summary>result, 4748 chars</summary>

````
1	# Rules for everything about recipes
2	
3	## Where comments are switched off, nobody writes
4	
5	If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
6	What stands there already stays readable.
7	The older call for a new comment doesn't check that yet.
8	
9	Holds in: [The recipe page](recipe-basics/recipe-page.md), [Comments](comments-ratings-sharing/comments.md).
10	
11	## An import says that the recipe is already there
12	
13	Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
14	Families collected the same dish several times without noticing.
15	
16	Holds in: [Writing and deleting recipes](recipe-basics/writing-and-deleting.md), [Importing web pages](importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](importing/migrations-bulk-and-zip.md).
17	
18	## What narrows recipes can be saved as a cookbook
19	
20	Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
21	People found a useful selection and then could not keep it as a cookbook.
22	
23	Holds in: [Recipe search and suggestions](recipe-basics/search-and-suggestions.md), [Query filters](cookbooks-organizers/query-filters.md).
24	
25	## A recipe that is changed outside the editor shows it in its timeline
26	
27	Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
28	Otherwise nobody understands why the dish came out differently.
29	
30	Holds in: [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).
31	
32	## A recipe made from another brings no links and no history
33	
34	Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
35	A copy claimed to have been cooked for years.
36	
37	Holds in: [Share links](comments-ratings-sharing/share-links.md), [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).
38	
39	## Folders of another app become tags
40	
41	A migration added from now on turns the fold
... [2248 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/general.md"
}
````
<details><summary>result, 7264 chars</summary>

````
1	# Rules for comments, timeline, ratings and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
8	Everybody else in the group may read it.
9	
10	## Only share links and media work without signing in
11	
12	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
13	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
14	
15	## The author is taken from the sign-in
16	
17	A new comment or timeline event is stored under the signed-in user.
18	A user named in the request is ignored, also when an admin sends it.
19	
20	## Comments, ratings and share links notify nobody
21	
22	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
23	Of the things in this area only timeline events do.
24	
25	## No length limit on texts
26	
27	The text of a comment and the subject and message of a timeline event have no maximum length in the API.
28	
29	## Paged lists of comments and events
30	
31	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
32	A page size of -1 returns everything and page -1 the last page.
33	
34	## Lists can be filtered and reordered
35	
36	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
37	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
38	
39	## Admin rights end at the group
40	
41	An admin may change and delete other users' comments and events only within the admin's own group.
42	These calls give an admin no access to another group.
43	
44	## Another group's things look missing
45	
46	Reading, changing or deleting a timeline event or share link of another group answers 404, exactly like one that does not exist, and so does reading such a comment.
47	
48	## Times are stored as UTC
49	
50	Event times and share link expiry times given with a time zone are converted to UTC for storage and returned as UTC.
51	
52	## Recipes are named by id when something
... [4764 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cooking/recipes/comments-ratings-sharing/comments.md"
}
````
<details><summary>result, 5055 chars</summary>

````
1	# Comments
2	
3	## Conversations have one level
4	
5	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
6	Deeper ones can't be read on a phone.
7	
8	## Comments are left out of print
9	
10	The comment section of a recipe page is not printed.
11	
12	## Recipe comments
13	
14	Written remarks on a recipe.
15	
16	### Comment: a text a user wrote on a recipe
17	
18	A comment belongs to one recipe and one author and has a text.
19	The text is stored without surrounding whitespace and is never empty.
20	
21	### Writing a comment
22	
23	When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
24	For a recipe outside the group the answer is 404 and nothing is stored.
25	
26	### Changing or deleting a comment
27	
28	Changing a comment replaces its text only; recipe and author stay.
29	A deleted comment is gone.
30	
31	### Switching comments off hides them in the app only
32	
33	A new recipe takes the household's setting for disabling comments.
34	Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.
35	
36	### Comments stay on the recipe they were written on
37	
38	A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
39	
40	## Comment calls
41	
42	Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.
43	
44	### Answer to a new comment
45	
46	A new comment is answered with 201 and the stored comment: id, recipe, text, creation and update time and the author.
47	A missing recipe id or a text of only whitespace answers 422.
48	
49	### What a comment tells about its author
50	
51	Each returned comment carries the author's user id, username, full name and whether the author is an administrator.
52	
53	### Comments of one recipe
54	
55	The comments of one recipe can be asked for by the recipe's slug.
56	This list is not paged and has no promised order.
57	
58	### Per-recipe list only works in one's own household
59	
60	Asking for the comments of one recipe by slug finds only recipes of the user's household.
61	For a recipe of another household, or an unknown slug, the call fails with a server error instead of 404, although the comments can be written and read otherwise.
62	
63	### Reading one comment
64	
65	On
... [2555 more characters]
````
</details>

**8. Grep** 
````
{
 "path": "/work/mealie/docs/product",
 "pattern": "(?i)comment|wrote|what people write",
 "glob": "{accounts,cooking/public-access,cooking/households,cooking/recipes/recipe-basics,cooking/recipes/importing}/**/*.md",
 "output_mode": "content",
 "-B": 3
}
````
<details><summary>result, 9380 chars</summary>

````
accounts/administration/ai-and-first-time-setup.md-101-
accounts/administration/ai-and-first-time-setup.md-102-### Trying the ingredient parser
accounts/administration/ai-and-first-time-setup.md-103-
accounts/administration/ai-and-first-time-setup.md:104:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
--
accounts/administration/managing-users-and-households.md-122-
accounts/administration/managing-users-and-households.md-123-### Defaults of household preferences
accounts/administration/managing-users-and-households.md-124-
accounts/administration/managing-users-and-households.md:125:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
--
accounts/users/registration.md-49-
accounts/users/registration.md-50-### The registration switches set preferences
accounts/users/registration.md-51-
accounts/users/registration.md:52:private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
--
cooking/households/preferences-and-profile.md-36-### A new household starts from the privacy of its group or registration
cooking/households/preferences-and-profile.md-37-
cooking/households/preferences-and-profile.md-38-A household created without preferences is private, and its recipes are not public, when its group is private.
cooking/households/preferences-and-profile.md:39:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
--
cooking/households/preferences-and-profile.md-50-
cooking/households/preferences-and-profile.md-51-### New recipes take the household's recipe defaults
cooking/households/preferences-and-profile.md-52-
cooking/households/preferences-and-profile.md:53:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
--
cooking/households/preferences-and-profile.md-77-
cooking/households/preferences-and-profile.md-78-### Preference fields left out revert to defaults
cooking/households/preferences-and-profile.md-79-
cooking/households/prefe
... [6880 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff; cd /work/handoff; python3 -I - <<'E'
import json,re,glob
r=[
("Deleting never takes along what somebody else wrote","Deleting a comment that has answers must not remove other people's answers: they stay readable in the same place (an empty place for the parent, or they move up), and this also has to hold when deleting a user removes that user's comments."),
("What people write to each other stays behind the sign-in","Answers are not comments standing directly under a recipe, so they must not appear in anything readable without sign-in (public recipe pages, share links, link previews), which already return a recipe's comments."),
("Conversations have one level","Answering an answer is allowed but stores it under the comment that started the conversation (parentId is that top comment), ordered by time, never nested deeper."),
("Where comments are switched off, nobody writes","The new replies call must answer 403 when the recipe has settings.disableComments (the old new-comment call not checking this is no model), while existing answers stay readable."),
("A changed text says that it was changed","Answers are a further kind of changeable text, so they need editedAt, null until the wording first changes and unchanged when the same wording is saved."),
("Names have at most 100 characters, texts at most 2000","An answer's text over 2000 characters is refused with 422, not cut, including when changed by PUT, although older comment texts have no limit."),
("Spaces alone are no text","The answer text is trimmed before saving and refused with 422 if then empty."),
("A repeated request adds only once","The new POST must accept an Idempotency-Key header, so the same user repeating the key on the same call within 24 hours gets the first answer and no second reply."),
("What is added to a recipe reaches across the households of its group","Members of any household of the group may answer and read on any recipe of the group, but another group's comment must look missing (404) and nothing is stored."),
("Additions are looked up across households","The recipe behind an answered comment must be looked up group-wide, not only in the user's household (the existing per-slug list is limited to the household and fails with a server error otherwise, so answers to other households' recipes can't be read through it as it is)."),
("An expected problem is not a server error","The new call answers caller-fixable problems (missing or foreign comment, bad input) with 4xx and detail.message, never the 500 that changing or deleting a missing comment currently gives."),
("Comments and timeline events are changed only by their author or an admin","An answer is changed or deleted only by its own author or an admin, so the author of the parent comment gets no rights over it."),
("Admin rights end at the group","An admin's right to change or delete answers stops at their own group."),
("The author is taken from the sign-in","The answer is stored under the sign
... [1916 more characters]
````
<details><summary>result, 41 chars</summary>

````
[] 24
Shell cwd was reset to /work/mealie
````
</details>

I've written `/work/handoff/rules.json` and I'm reporting the result now.

It has 24 rules, most important first, and every title matches a heading in `docs/product/`. Nothing in the project was changed.

The ones most likely to make the result wrong if missed:
- **Deleting a comment:** other people's answers must survive, including when a user is deleted.
- **Public access:** answers must not appear on public recipe pages, share links or link previews, which already show comments.
- **Nesting:** there is only one level, so answering an answer attaches it to the top comment.
- **Comments switched off:** the new call must answer 403.
- **New text:** answers need `editedAt`, a 2000-character limit, trimming with blank text refused, and `Idempotency-Key` support.
