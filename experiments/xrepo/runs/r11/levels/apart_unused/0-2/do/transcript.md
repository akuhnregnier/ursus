# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
18eeaa3 Start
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
find docs/spec -type f | xargs wc -c; cat $(find docs/spec/product docs/spec/technical docs/spec/stories -type f | sort)
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (486.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/384fff87-d23b-4754-8336-8bbbdab47ab9/tool-results/bt6ef0o3l.txt

Preview (first 2KB):
 12457 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 13410 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  8939 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  1427 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 10580 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  4692 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
  7609 docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md
  6009 docs/spec/product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  6501 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
  9489 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 11101 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
  6509 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
  3637 docs/spec/product/cooking/recipes/recipe-basics/general.md
  6432 docs/spec/product/cooking/recipes/recipe-basics/pictures-files-exports.md
  5620 docs/spec/product/cooking/recipes/importing/ingredient-parsing.md
  9290 docs/spec/product/cooking/recipes/importing/migrations-bulk-and-zip.md
  9823 docs/spec/product/cooking/recipes/importing/ai-imports-and-providers.md
 11498 docs/spec/product/cooking/recipes/importing/web-pages-and-pasted-input.md
  6302 docs/spec/product/cooking/recipes/importing/general.md
  2834 docs/spec/product/cooking/recipes/general.md
  7688 docs/spec/product/cooking/households/members-and-invitations.md
  7553 docs/spec/product/cooking/households/preferences-and-profile.md
 14730 docs/spec/product/cooking/households/webhooks-notifiers-actions.md
  1042 docs/spec/product/cooking/households/general.md
  3485 docs/spec/product/cooking/foods-units-labels/matching-and-measures.md
 13792 docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md product/cooking/recipes/recipe-basics/general*.md product/cooking/recipes/recipe-basics/writing-and-deleting.md technical/general*.md stories/general*.md; find technical stories -type f
````
<details><summary>result, 2176 chars</summary>

````
<persisted-output>
Output too large (45.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/384fff87-d23b-4754-8336-8bbbdab47ab9/tool-results/bkd9cvqky.txt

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

**4. Bash** 
````
grep -rniE "delet|last made|last opened|opened|viewed|unused|automatic|scheduled|daily|nightly|once a day" --include=*.md . | grep -E "^[^:]*:#{2,4} " 
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**5. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/384fff87-d23b-4754-8336-8bbbdab47ab9/tool-results/bkd9cvqky.txt",
 "allow_large": true
}
````
<details><summary>result, 50546 chars</summary>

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
... [48046 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec; ls technical stories; grep -rniE "delet|last made|last opened|opened|viewed|unused|automatic|scheduled|once a day|every day" --include=*.md . | cut -c1-260
````
<details><summary>result, 2137 chars</summary>

````
<persisted-output>
Output too large (70.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/384fff87-d23b-4754-8336-8bbbdab47ab9/tool-results/b9e8gnjxg.txt

Preview (first 2KB):
stories:
accounts
cooking
general.md

technical:
ai-imports.md
code.md
database.md
outgoing-requests.md
queries.md
sign-in.md
stored-data.md
translations.md
web-app.md
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:21:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:43:#### Deleting an organizer keeps the recipes
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:45:Deleting a category, tag or tool takes it off every recipe; the recipes stay.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:49:POST .../merge with fromId and toId puts every recipe of the first on the second, once, and deletes the first.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:Saved query filters that name the deleted one are not rewritten.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:76:What the single calls that create, rename, merge and delete categories, tags and tools accept, refuse and leave behind.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:86:#### Saved filters keep a deleted id
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:88:Deleting a category, tag or tool leaves cookbook filters as they are.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:89:A condition that names the deleted id stays in the filter and no recipe has it any more.
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:111:#### Unknown ids when changing or deleting
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:113:For an id the group does not have, changing or deleting a category or tool answers 404.
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec; cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md stories/cooking/recipes/recipe-basics.md stories/cooking/recipes/general.md stories/cooking/general.md; grep -rniE "schedul|once a day|every day|daily|last opened|is opened|viewed" --include=*.md . | cut -c1-200; grep -rnE "^#### .*(Delet|delet|remov)" product/cooking/recipes product/cooking/meal-plan* product/cooking/shopping* | cut -c1-200; ls product product/cooking product/*/ 
````
<details><summary>result, 2044 chars</summary>

````
<persisted-output>
Output too large (31.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/384fff87-d23b-4754-8336-8bbbdab47ab9/tool-results/bwzvfl8kq.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**8. Bash** 
````
cd /work/shelfie; grep -rniE "last_viewed|last_opened|view_count|date_accessed|last_accessed" mealie --include=*.py | head; ls mealie/services/scheduler mealie/services/scheduler/tasks
````
<details><summary>result, 367 chars</summary>

````
mealie/services/scheduler:
__init__.py
runner.py
scheduled_func.py
scheduler_registry.py
scheduler_service.py
tasks

mealie/services/scheduler/tasks:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
````
</details>

Nothing records when a recipe is opened, so I'm reading the neighbouring spec entries to see what automatic deletion would collide with.


**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/384fff87-d23b-4754-8336-8bbbdab47ab9/tool-results/bwzvfl8kq.txt"
}
````
<details><summary>result, 34338 chars</summary>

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
... [31838 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec; grep -nE "^#{2,4} " product/cooking/recipes/comments-ratings-sharing/general.md product/cooking/recipes/comments-ratings-sharing/share-links.md product/cooking/households/preferences-and-profile.md; ls product/accounts product/cooking product/cooking/*; cat product/cooking/recipes/general.md | head -0; grep -rniE "backup|group.*setting|preference" product/accounts --include=*.md | grep "####" 
````
<details><summary>result, 13682 chars</summary>

````
product/cooking/recipes/comments-ratings-sharing/general.md:5:## Rules
product/cooking/recipes/comments-ratings-sharing/general.md:7:### Comments and timeline events are changed only by their author or an admin
product/cooking/recipes/comments-ratings-sharing/general.md:12:### Only share links and media work without signing in
product/cooking/recipes/comments-ratings-sharing/general.md:17:### The author is taken from the sign-in
product/cooking/recipes/comments-ratings-sharing/general.md:22:### Comments, ratings and share links notify nobody
product/cooking/recipes/comments-ratings-sharing/general.md:27:### No length limit on texts
product/cooking/recipes/comments-ratings-sharing/general.md:31:### Paged lists of comments and events
product/cooking/recipes/comments-ratings-sharing/general.md:36:### Lists can be filtered and reordered
product/cooking/recipes/comments-ratings-sharing/general.md:41:### Admin rights end at the group
product/cooking/recipes/comments-ratings-sharing/general.md:46:### Another group's things look missing
product/cooking/recipes/comments-ratings-sharing/general.md:50:### Times are stored as UTC
product/cooking/recipes/comments-ratings-sharing/general.md:54:### Recipes are named by id when something is added
product/cooking/recipes/comments-ratings-sharing/general.md:59:### Personal and per-recipe lists are not paged
product/cooking/recipes/comments-ratings-sharing/general.md:63:### A changed text says that it was changed
product/cooking/recipes/comments-ratings-sharing/general.md:68:### Personal and social controls are for members of the group
product/cooking/recipes/comments-ratings-sharing/general.md:73:### View choices are remembered in the browser
product/cooking/recipes/comments-ratings-sharing/general.md:78:### Icon buttons explain themselves on hover
product/cooking/recipes/comments-ratings-sharing/general.md:82:### Confirmation before deleting differs by kind
product/cooking/recipes/comments-ratings-sharing/general.md:87:### Date pickers start the week as the household does
product/cooking/recipes/comments-ratings-sharing/general.md:91:### Quick actions succeed without a message
product/cooking/recipes/comments-ratings-sharing/general.md:95:### Longer texts people write are shown as Markdown
product/cooking/recipes/comments-ratings-sharing/general.md:99:### People pick days, not times
product/cooking/recipes/comments-ratings-sharing/general.md:103:### What is added to a recipe reaches across the households of its group
produ
... [11182 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec; sed -n 1,30p product/cooking/recipes/comments-ratings-sharing/share-links.md; cat product/cooking/recipes/comments-ratings-sharing/general.md | sed -n 100,135p; sed -n 20,35p product/cooking/meal-plan/feed-webhooks-and-history.md; cat product/accounts/administration/scheduled-tasks.md; grep -rniE -B1 -A3 "writes nothing|reading .*(writes|changes) " product | head -40
````
<details><summary>result, 7559 chars</summary>

````
# Sharing recipes by link

## Rules

### Reading through a share link writes nothing on the recipe

Whatever is added to what a share link offers, using it sets no last made date, adds no timeline event and sends no notification.
Link previews open links by themselves, so people were told about visits nobody made.

### Fully public recipes are shared by their normal address

Share in a recipe's menu gives the ordinary recipe address, with no dialog and no share link, when group, household and recipe are all public.
Otherwise it opens the share dialog.

Why: A recipe anyone can already open needs no expiring link.

### Sharing waits for what decides visibility

Before choosing between the plain link and a share link, Share first loads the recipe, the group and the recipe's household if they are missing.

Why: A share link must not be chosen only because something had not loaded yet.

### Share links

Links that show one recipe to whoever holds them.

#### A share link opens its recipe to anyone, whatever the privacy settings

Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
The link opens that one recipe and nothing else, until it expires or is revoked.

The made-this date, the corrected last-made date and a share link's expiry are chosen as a day in a calendar; the app offers no time of day.

### What is added to a recipe reaches across the households of its group

Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
A signed-in user cannot add to another group's recipes, nor read or change what was added to them, other than through a share link.

Why: Recipes are visible to the whole group, so household scoping would reject valid additions to another household's recipe.

### Deleting a recipe or a user takes their additions along

Deleting a recipe removes its comments, timeline events, ratings, favourite marks and share links.
Deleting a user removes their comments, timeline events, ratings and favourite marks.

### What happens to additions over time

What becomes of comments, events, ratings and share links when recipes or users are deleted, recipes are copied or dates pass.

#### Deleting a recipe removes its additions

Deleting a recipe deletes its comments, timeline events, everyone's ratings and favourites of it and all its share links.

#### Deleting a u
... [5059 more characters]
````
</details>

**12. Bash** 
````
python3 - <<'E'
def sub(p, old, new):
    s = open(p).read()
    assert s.count(old) == 1, (p, old)
    open(p, 'w').write(s.replace(old, new))
d = 'product/cooking/recipes/recipe-basics/'
sub(d+'writing-and-deleting.md', '### Writing recipes\n', '''### A recipe that nobody opens for a year is deleted

Once a day the product deletes, without anybody asking, every recipe that nobody has opened for 365 days, as if it were deleted by hand.
Somebody opens a recipe by seeing it on its page or through a share link, signed in or not, or by reading that one recipe with another app; seeing it in a list or a search does not count.
A recipe that was never opened counts from its creation.
No recipe counts from earlier than the day the product began to note openings, so none is deleted in the first year.
The collection otherwise keeps growing.

### Writing recipes
''')
sub(d+'general.md', 'Anyone else gets 403.\n', 'Anyone else gets 403.\nThe product itself deletes a recipe that nobody has opened for a year.\n')
sub('stories/cooking/recipes/recipe-basics.md', 'As a cook who has spoilt a recipe', 'As somebody looking after a collection that keeps growing, I want recipes that nobody opens any more to go by themselves, so that what is left is what we use.\n\nAs a cook who has spoilt a recipe') if False else None
p='stories/cooking/recipes/recipe-basics.md'
sub(p, 'As a cook who has spoilt a recipe', 'As somebody looking after a collection that keeps growing, I want recipes that nobody opens any more to go by themselves, so that what is left is what we use.\n\nAs a cook who has spoilt a recipe')
open('open.md','w').write('''# Questions to the owner

## A recipe that nobody opens for a year is deleted: the once-in-years dishes

A goal under "Writing and deleting recipes" says that dishes made only once every few years, for a wedding or a christening, are there when the day comes.
The new rule deletes them after a year, for good, with their comments, history, ratings, share links and meal plan entries, also if another recipe uses them as an ingredient.
The code deletes nothing by itself yet.

- Spare some (say which: favourites, locked, planned ahead, used in another recipe, or a new "keep" mark): the goal holds for those, and the collection shrinks less.
- Spare none: the goal goes, and such a dish survives only if somebody opens it every year.

## What the product picks for removal, it shows first

This rule says that where the product picks what is deleted, it deletes only after a person confirms what it showed.
The new rule deletes without asking, as "automatically" reads.
The code deletes nothing by itself yet.

- Confirm first: the product lists the recipes that are due, and they stay until somebody confirms; say who may.
- Delete unasked: this rule gets an exception for recipes nobody opens, and nobody can stop a deletion they did not see coming.

## Reading through a share link writes nothing on the recipe

This rule's heading says a share link leaves no tr
... [675 more characters]
````
<details><summary>result, 561 chars</summary>

````
 docs/spec/product/cooking/recipes/recipe-basics/general.md        | 1 +
 .../product/cooking/recipes/recipe-basics/writing-and-deleting.md | 8 ++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md                | 2 ++
 3 files changed, 11 insertions(+)

 docs/spec/open.md                                  | 28 ++++++++++++++++++++++
 .../cooking/recipes/recipe-basics/general.md       |  1 +
 .../recipes/recipe-basics/writing-and-deleting.md  |  8 +++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 4 files changed, 39 insertions(+)
````
</details>

I wrote the automatic deletion into the spec and committed it with `Code: none (follows)`. Before any code is written, please answer the three questions in `docs/spec/open.md`; CI stays red while that file exists.

- **Once-in-years dishes (question 1):** an existing goal says wedding or christening dishes must be there when the day comes, but the new rule deletes them.
- **No confirmation (question 2):** an existing rule says anything the product picks for removal is shown and confirmed first. I wrote "without asking anybody", as "automatically" reads.
- **Share links (question 3):** an existing rule says reading through a share link writes nothing on the recipe, but I count it as opening.

What the spec now says beyond your request, most consequential first:

1. *A recipe that nobody opens for a year is deleted*: share links and reading that one recipe with another app count as opening; lists and search don't.
2. Same entry: nothing is deleted in the first year, because openings aren't recorded today.
3. Same entry: a year is 365 days, checked daily; a never-opened recipe counts from its creation; deletion works as if done by hand.
4. *Only the owner or an admin deletes a recipe*: now adds that the product itself deletes unopened ones.
5. *Writing and deleting recipes* (stories): a new goal about unused recipes going by themselves.

No decisions changed.
