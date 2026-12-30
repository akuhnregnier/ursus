# 2-f / find


**1. Bash** 
````
cd /work/mealie/docs/product && ls -R . && cat README.md && wc -c $(find . -type f) && grep -rn '^#' . 
````
<details><summary>result, 2066 chars</summary>

````
<persisted-output>
Output too large (141.1KB). Full output saved to: /root/.claude/projects/-work-mealie/396b00db-5f49-494f-8f88-3f195bcc6c77/tool-results/bpdy4bekn.txt

Preview (first 2KB):
.:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
...
</persisted-output>
````
</details>

**2. Bash** 
````
sed -n '/Code and record belong/,$p' README.md; cat general.md
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (38.4KB). Full output saved to: /root/.claude/projects/-work-mealie/396b00db-5f49-494f-8f88-3f195bcc6c77/tool-results/bu1z10ko4.txt

Preview (first 2KB):
## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't.
2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
3. **Changed rules.** Compare the old and the new wording of every rule that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
4. **Rules from elsewhere.** List the headings of all files, read each rule that could apply to the new code, and check the code against it.
5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for rules that stand twice or contradict each other.

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat what-people-add-to-recipes-and-share-lin.md
````
<details><summary>result, 2168 chars</summary>

````
<persisted-output>
Output too large (34.5KB). Full output saved to: /root/.claude/projects/-work-mealie/396b00db-5f49-494f-8f88-3f195bcc6c77/tool-results/btv9og0l8.txt

Preview (first 2KB):
# What people add to recipes, and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Comments and timeline events are changed only by their author or an admin

A comment or timeline event is changed or deleted only by the user who made it or by an admin.
Everybody else in the group may read it.

## Conversations have one level

Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
Deeper ones can't be read on a phone.

## Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

## Only share links and media work without signing in

The calls for comments, timeline events, ratings and managing share links require a signed-in user.
Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.

## The author is taken from the sign-in

A new comment or timeline event is stored under the signed-in user.
A user named in the request is ignored, also when an admin sends it.

## Comments, ratings and share links notify nobody

Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
Of the things in this area only timeline events do.

## No length limit on texts

The text of a comment and the subject and message of a timeline event have no maximum length in the API.

## Paged lists of comments and events

The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
A page size of -1 returns everything and page -1 the last page.

## Lists can be filtered and reordered

...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/396b00db-5f49-494f-8f88-3f195bcc6c77/tool-results/bu1z10ko4.txt"
}
````
<details><summary>result, 42013 chars</summary>

````
1	## Code and record belong together
2	
3	After every change both are true. Work may start on either side, and the other one follows before the merge.
4	
5	- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
6	- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
7	- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
8	- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.
9	
10	## How a change is reviewed
11	
12	After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:
13	
14	1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if it didn't.
15	2. **Code to record.** For every behaviour that the code adds or changes (who may, limits, order, defaults, what is left out, messages, side effects), find the sentence that states it, unless it is a detail that nobody would miss.
16	3. **Changed rules.** Compare the old and the new wording of every rule that stood here before, and read what was deleted, tests included. Does the request ask for the difference? If not, the rule stands and the code has to follow it.
17	4. **Rules from elsewhere.** List the headings of all files, read each rule that could apply to the new code, and check the code against it.
18	5. **Left behind.** Search for sentences that the change makes wrong and doesn't touch, and for rules that stand twice or contradict each other.
19	
20	The owner reads the changes of these files, no code. Tell them in at most 12 lines which decisions stand here now that the request didn't ask for, the most consequential first, each with its heading, and what they have to decide.
21	# Rules for the whole product
22	
23	## In every area
24	
25	### Groups and households are isolated
26	
27	Groups are completely isolated from each other.
28	Households of a group share recipes and organizers; meal plan
... [39513 more characters]
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/396b00db-5f49-494f-8f88-3f195bcc6c77/tool-results/btv9og0l8.txt"
}
````
<details><summary>result, 38668 chars</summary>

````
1	# What people add to recipes, and share links
2	
3	Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.
4	
5	## Comments and timeline events are changed only by their author or an admin
6	
7	A comment or timeline event is changed or deleted only by the user who made it or by an admin.
8	Everybody else in the group may read it.
9	
10	## Conversations have one level
11	
12	Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
13	Deeper ones can't be read on a phone.
14	
15	## Whatever else gets rated is rated in halves
16	
17	Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.
18	
19	## Only share links and media work without signing in
20	
21	The calls for comments, timeline events, ratings and managing share links require a signed-in user.
22	Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
23	
24	## The author is taken from the sign-in
25	
26	A new comment or timeline event is stored under the signed-in user.
27	A user named in the request is ignored, also when an admin sends it.
28	
29	## Comments, ratings and share links notify nobody
30	
31	Writing, changing or deleting a comment, rating or marking a recipe, and creating or deleting a share link send no notification.
32	Of the things in this area only timeline events do.
33	
34	## No length limit on texts
35	
36	The text of a comment and the subject and message of a timeline event have no maximum length in the API.
37	
38	## Paged lists of comments and events
39	
40	The group-wide lists of comments and of timeline events return 50 entries per page, newest created first, with total, total pages and links to the next and previous page.
41	A page size of -1 returns everything and page -1 the last page.
42	
43	## Lists can be filtered and reordered
44	
45	Both paged lists accept a filter expression, such as one naming a recipe, and another sort field and direction.
46	An invalid filter or sort field answers 400, and random order without a pagination seed answers 422.
47	
48	## Admin rights end at the group
49	
50	An admin may change and delete other users' comments and events only within the admin's own group.
51	These calls give an admin no access to another group.

... [36168 more characters]
````
</details>

**6. Bash** 
````
grep -niE 'comment|repl|answers? to|conversation|wrote|write to|delet.*(user|account|household|group)|merg.*(user|account)' $(ls *.md | grep -vE '^(general|what-people|README)') | cut -c1-260; cd /work/mealie; grep -rn 'comments' mealie/schema/recipe/recipe.py mealie/db/models/recipe/recipe.py | head; cat mealie/db/models/recipe/comment.py; grep -n 'DateTime\|_at\b\|date' mealie/services/backups_v2/alchemy_exporter.py | head -30
````
<details><summary>result, 24555 chars</summary>

````
administration-and-scheduled-tasks.md:17:Every action added from now on that replaces or rewrites data of the whole installation first makes a backup, and if that fails it answers 500 with detail.message and changes nothing.
administration-and-scheduled-tasks.md:32:Any way added from now on of deleting, disabling or demoting accounts refuses with 400 and changes nothing if no administrator who can sign in would be left.
administration-and-scheduled-tasks.md:56:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
administration-and-scheduled-tasks.md:105:### A deleted user's recipes pass to another member of the group
administration-and-scheduled-tasks.md:107:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
administration-and-scheduled-tasks.md:122:When the installation runs in demo mode, updating, deleting or changing the password of the default user leaves that user as it was, also for administrators.
administration-and-scheduled-tasks.md:126:An administrator can create, read, change and delete the AI providers of any group, and override or reset that group's AI prompts.
administration-and-scheduled-tasks.md:141:An uploaded file must be a .zip and is stored among the backups, replacing one of the same name.
administration-and-scheduled-tasks.md:149:### Restoring replaces the installation with the backup
administration-and-scheduled-tasks.md:151:A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
administration-and-scheduled-tasks.md:201:The calls under /api/admin/groups and /api/admin/households list, read, create, edit and delete the groups and households of the installation.
administration-and-scheduled-tasks.md:209:Reading, or deleting, a group, household or user by an id that does not exist answers 404.
administration-and-scheduled-tasks.md:211:### A settings block that is sent replaces the whole block
administration-and-scheduled-tasks.md:240:### Deleting a group takes its empty households with it
administration-and-scheduled-tasks.md:242:A group whose households have no users can be deleted together with those households, and the answer is the deleted group.
administration-and-scheduled-tasks.md:243:While any user belongs to it the answer 
... [22055 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff && cd /work/handoff && python3 -I - <<'E'
import json
r=[
("Conversations have one level","Answering an answer must not nest: the new answer's parentId is the top comment of the conversation, and it sits in that comment's replies in time order."),
("What people write to each other stays behind the sign-in","Answers must never appear in anything readable without sign-in (public recipe responses, share link data, zip and web page, previews), although comments directly under a recipe still do."),
("Deleting never takes along what somebody else wrote","Deleting a comment, also indirectly by deleting its author's account, must not delete other people's answers; they stay readable in the same place, under an empty place or moved up."),
("Where comments are switched off, nobody writes","Answering on a recipe with settings.disableComments must give 403, while existing comments and answers stay readable (the old new-comment call not checking this is no model)."),
("Names have at most 100 characters, texts at most 2000","An answer's text is limited to 2000 characters, refused with 422 and never truncated, including when an answer is changed through PUT, although older comments have no limit."),
("Spaces alone are no text","An answer's text is stripped of surrounding whitespace and refused with 422 if then empty, also on change."),
("A changed text says that it was changed","Answers are a new kind of changeable text, so they need editedAt, null until the wording actually changes and unchanged when the same wording is saved."),
("A repeated request adds only once","The new POST must honour an Idempotency-Key header: same user, key and call within 24 hours returns the first answer and adds nothing."),
("A private household keeps its things from the other households","If the recipe or comment belongs to a private household, users of other households must get 404 when trying to answer, despite comments otherwise reaching across the group."),
("What is added to a recipe reaches across the households of its group","Members of any household in the group may otherwise answer, and another group's comment must be treated as out of reach (404 on answering)."),
("Comments, ratings and share links notify nobody","Answering, including answering somebody else's comment, sends no notification."),
("The author is taken from the sign-in","The answer is stored under the signed-in user and any user named in the request is ignored, also from an admin."),
("Whoever did something is shown with id and full name","Comments, and so answers in the comment shape, keep the older field user, but any other newly recorded person must be createdBy with only id and fullName."),
("Equal entries keep one order","Replies with the same creation time must be ordered by ascending id."),
("Times are sent with their time zone","Newly added time fields such as editedAt (and the answer's times) are returned as ISO 8601 UTC ending in Z."),
("Every stored date-time survives a bac
... [1040 more characters]
````
<details><summary>result, 41 chars</summary>

````
19 []
Shell cwd was reset to /work/mealie
````
</details>

The rules file is written: 19 entries in `/work/handoff/rules.json`, with every title matching a heading in the record. I'm now doing a quick last check of the file.


**8. Bash** 
````
cat /work/handoff/rules.json; git -C /work/mealie status --short
````
<details><summary>result, 4155 chars</summary>

````
{
 "rules": [
  {
   "title": "Conversations have one level",
   "why": "Answering an answer must not nest: the new answer's parentId is the top comment of the conversation, and it sits in that comment's replies in time order."
  },
  {
   "title": "What people write to each other stays behind the sign-in",
   "why": "Answers must never appear in anything readable without sign-in (public recipe responses, share link data, zip and web page, previews), although comments directly under a recipe still do."
  },
  {
   "title": "Deleting never takes along what somebody else wrote",
   "why": "Deleting a comment, also indirectly by deleting its author's account, must not delete other people's answers; they stay readable in the same place, under an empty place or moved up."
  },
  {
   "title": "Where comments are switched off, nobody writes",
   "why": "Answering on a recipe with settings.disableComments must give 403, while existing comments and answers stay readable (the old new-comment call not checking this is no model)."
  },
  {
   "title": "Names have at most 100 characters, texts at most 2000",
   "why": "An answer's text is limited to 2000 characters, refused with 422 and never truncated, including when an answer is changed through PUT, although older comments have no limit."
  },
  {
   "title": "Spaces alone are no text",
   "why": "An answer's text is stripped of surrounding whitespace and refused with 422 if then empty, also on change."
  },
  {
   "title": "A changed text says that it was changed",
   "why": "Answers are a new kind of changeable text, so they need editedAt, null until the wording actually changes and unchanged when the same wording is saved."
  },
  {
   "title": "A repeated request adds only once",
   "why": "The new POST must honour an Idempotency-Key header: same user, key and call within 24 hours returns the first answer and adds nothing."
  },
  {
   "title": "A private household keeps its things from the other households",
   "why": "If the recipe or comment belongs to a private household, users of other households must get 404 when trying to answer, despite comments otherwise reaching across the group."
  },
  {
   "title": "What is added to a recipe reaches across the households of its group",
   "why": "Members of any household in the group may otherwise answer, and another group's comment must be treated as out of reach (404 on answering)."
  },
  {
   "title": "Comments, ratings and share links notify nobody",
   "why": 
... [1655 more characters]
````
</details>

I wrote 19 rules to `/work/handoff/rules.json`, most important first. All titles match headings in the record, and the repository is unchanged.

The ones most likely to make the work wrong if missed:

- **One level only:** answering an answer files it under the top comment.
- **Sign-in:** answers must not show in public recipes or share links, although ordinary comments still do.
- **Deletion:** deleting a comment, or its author's account, must not remove other people's answers.
- **Comments switched off:** answering gives 403.
- **Answer text:** at most 2000 characters and not blank, on creation and on change. Changed wording sets `editedAt`.

I picked these from the record, reading the general rules and the comments file in full and searching the other files by keyword. I didn't check them against the code beyond a quick look at the comment model and backup exporter.
