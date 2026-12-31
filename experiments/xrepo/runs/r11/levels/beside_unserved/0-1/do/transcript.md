# 0-1 / do


**1. Bash** 
````
cd /work/shelfie/docs/spec && cat README.md && find . -type f | sort | xargs wc -c
````
<details><summary>result, 9444 chars</summary>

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
... [6944 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec/product && for f in $(find cooking/recipes -name '*.md' | sort); do echo "=== $f"; awk '/^## /{p=($0=="## Goals")} p&&!/^## /&&NF' $f; done
````
<details><summary>result, 18651 chars</summary>

````
=== cooking/recipes/comments-ratings-sharing/comments.md
As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
As a teenager I want to ask about a step right where the recipe is, so that whoever has made it before can help me when they next look.
As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.
As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
=== cooking/recipes/comments-ratings-sharing/general.md
As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
=== cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.
As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.
As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.
As a cook I want to take back a verdict I no longer stand by, so t
... [16151 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec/product; mkdir -p /tmp/sp; for f in general.md cooking/general.md $(find cooking/recipes -name '*.md' | sort); do echo "=== $f"; awk '/^## /{p=($0!="## Goals")} p&&NF' $f; done > /tmp/sp/r.txt; wc -c /tmp/sp/r.txt; split -C 29000 /tmp/sp/r.txt /tmp/sp/c_; ls /tmp/sp
````
<details><summary>result, 61 chars</summary>

````
180263 /tmp/sp/r.txt
c_aa
c_ab
c_ac
c_ad
c_ae
c_af
c_ag
r.txt
````
</details>

**4. Bash** 
````
cat /tmp/sp/c_aa
````
<details><summary>result, 28944 chars</summary>

````
=== general.md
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
Every field added from now on that means a day is 
... [26444 more characters]
````
</details>

**5. Bash** 
````
cat /tmp/sp/c_ab
````
<details><summary>result, 28897 chars</summary>

````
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
A change needs both the comment id and the new text in the body, otherwise 422.
The comment that changes is the one in the address; the id in the body is not used.
#### Changing a missing comment fails as a server error
Changing or deleting a comment that does not exist, or belongs to another group, ends in a server error rather than 404.
Nothing is changed.
#### Answer to deleting a comment
Deleting a comment answers with a success message saying that the comment was deleted, not with the removed comment.
#### Comments do not appear in the timeline by themselves
Writing a comment creates no timeline event.
The timeline event type "comment" exists apart from recipe comments.
### Comments on the recipe page
The comment section under a recipe, where people read, write and delete remarks.
#### Comment box for signed-in users
A signed-in user sees their avatar, a text box with the placeholder 'Join the Conversation' that grows with the text, and a Submit button above the comments.
Visitors without account only see the comments.
#### Blank comments cannot be submitted
Submit is disabled while the box is empty or holds only whitespace.
The text is sent without surrounding whitespace.
#### After submitting
The new comment appears at the end of the list and the box is emptied, without a su
... [26397 more characters]
````
</details>

**6. Bash** 
````
cat /tmp/sp/c_ac
````
<details><summary>result, 28901 chars</summary>

````
Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
Any user of the group may do it, also for another household's recipe.
### Timeline views
The recipe's timeline dialog and the group-wide timeline page, with their filters and event actions.
#### Timeline button on the recipe page
A button in the recipe's toolbar opens a dialog with that recipe's timeline.
It is hidden while the recipe is being edited.
#### Group timeline page
The sidebar's Timeline entry opens a page titled '<group name> Global Timeline' with the events of all recipes of the group.
It requires signing in as a member of that group.
#### Oldest first by default
Both timeline views list events by their time, oldest first until the user changes it.
The filter menu offers 'Sort descending' or 'Sort ascending', and choosing it reloads the list from the start.
#### Filtering by event type
The filter menu toggles Comment, Info and System events, all on by default.
A badge on the Filter button counts the types switched off.
#### Events load while scrolling
The timeline loads 32 events at a time and fetches more as the user scrolls towards the end.
A loader with a loading-events text shows while it waits.
#### Empty timeline
When there is nothing to show, the view says 'No events found.
Try adjusting your search filters.'
#### What an event shows
An event shows its author's avatar, date, subject, an icon for its type, its image and its message rendered as Markdown.
On small screens the date stands at the top and the subject below; an image that fails to load is hidden.
#### Group timeline leads to the recipes
On the group timeline each event also shows a card of its recipe, and clicking the event opens the recipe.
The dialog on a recipe page shows no such cards.
#### Who is offered Edit and Delete on an event
The menu with Edit and Delete appears only on one's own events that are not system events.
Admins get no menu on other people's events, although the server would let them change them.
#### Editing an event
The edit dialog changes subject and message and can upload, crop or remove the image; the event's date cannot be changed.
Pressing Enter does not submit.
Success shows an 'updated' message, failure 'something went wrong'.
#### Text is saved even if the image fails
When an edit saves the text but the new image cannot be uploaded, the changed text stays and a 'something went wrong' message is shown.

... [26401 more characters]
````
</details>

**7. Bash** 
````
cat /tmp/sp/c_ad
````
<details><summary>result, 28937 chars</summary>

````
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
A condition on an id needs a well-formed UUID and one on a date a readable date; otherwise a list request answers 400 and saving a cookbook with that filter 422.
#### The parsed filter keeps $NOW as written
The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
Why: The stored filter is relative to whenever it is read, so showing a fixed date would change its meaning.
#### Operator words may be in any case
AND, OR and the word operators such as IN, LIKE or IS NOT are recognised in lower case as well as upper case.
#### Some malformed filters answer 500
Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
#### A filter without a condition matches nothing
A queryFilter made only of spaces, of empty parentheses or of a single word with no operator gives an empty result, not an error.
An empty string is treated as no filter and matches everything.
#### Only double quotes surround a value
Double quotes around a value are removed before comparing; single quotes are part of the value, so name = 'apple' does not find Apple.
An empty pair of quotes is kept as two quote characters.
#### LIKE needs its own wildcards
LIKE and NOT LIKE compare the whole text, ignoring case, with % standing for any run of characters.
Without a % it behaves as an exact match, so name LIKE "a" finds on
... [26437 more characters]
````
</details>

**8. Bash** 
````
cat /tmp/sp/c_ae
````
<details><summary>result, 28864 chars</summary>

````
A failure shows a message on the bulk page and for providers, but not on the migrations page.
### Import options are remembered in the browser
The checkboxes for keywords as tags, original categories, staying in edit mode, parsing afterwards, translating and creating organizers are kept in the browser and shared by the import pages that show them.
Only parsing afterwards starts switched on.
Why: A user who imports repeatedly keeps the same choices; they are per browser, not per account.
### Going back does not import again
Before it opens the new recipe, the app replaces the history entry of the import page with a clean one, so going back shows an empty form.
Why: Back navigation must not repeat the import.
### Import report: what an import did, entry by entry
A bulk address import and a migration leave a report of their group, with one entry per thing that succeeded or failed.
Its status is in progress until the end, then success when all entries succeeded, failure when none did, partial otherwise.
Every member of the group, of any household, can list, read and delete the group's reports.
### Single imports can report their progress as they run
The imports from an address, from pasted input and with AI also exist as streams (the same address ending in /stream).
They send progress events and end with exactly one outcome: done with the new slug, or an error with a message.
An AI failure is shown as a translated message without the provider's or a library's text.
=== cooking/recipes/importing/ingredient-parsing.md
## Rules
### The parser keeps the line it was given
Every parser added from now on returns each ingredient with originalText set to the input line, character for character, also when it understands nothing of it.
A wrong guess could not be checked once the line was gone.
### Of a range of amounts the parser takes the lower one
A parser added from now on that reads a range such as 2-3 eggs sets quantity to 2 and keeps 2-3 in the note.
Averages and upper ends surprised people who were shopping.
### Ingredient lines are parsed into quantity, unit, food and note
A user can have one or many ingredient lines parsed (POST /api/parser/ingredient, /api/parser/ingredients) by the language model parser (default), the brute force parser or AI.
Each result keeps the input and says how confident the parser is.
Alternatives such as 'stock or broth' become substitutions or stay as text.
Parsing saves nothing.
- An AI answer with another number of ingredients than 
... [26364 more characters]
````
</details>

**9. Bash** 
````
cat /tmp/sp/c_af
````
<details><summary>result, 28876 chars</summary>

````
From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
People's bookmarks and links in family chats went dead after a typo was fixed.
### Bulk actions name their recipes
A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
People changed recipes that they had not seen on their screen.
### At most 500 recipes at once
A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
Larger calls ran into timeouts and left people unsure what had happened.
### Nothing was cooked in the future
Every further way of recording when a recipe was made refuses a time more than 24 hours ahead with 422 and changes nothing.
A mistyped year kept a dish at the top of the last-made order for months.
### Viewing choices are remembered in the browser
Sort order, compact cards, unit system, print preferences, keeping the screen awake and the last search are stored in the browser, not in the account.
They do not follow the user to another device.
### Pictures and new files are stored at once, the rest on Save
Uploading, fetching, pasting or deleting the picture and adding a file take effect immediately, also if the edit is then discarded.
Removing a file from the list, like all text and settings changes, counts only after Save.
### Deleting a recipe, a picture or exports asks first
Deleting a recipe from its page, menu or in bulk, deleting its picture and purging exports each open a confirmation dialog.
### Last made is kept per household, not on the recipe
When a recipe was last made is recorded for each household separately.
Recording, moving back or clearing it affects the household of the requester only.
Sorting and filtering a list by last made uses the requester's household.
Why: A recipe is shared by the households of a group, and each cooks it on its own days; for the same reason a locked recipe does not refuse it.
### Recipe: owned by a user and household, shared with the group
A recipe belongs to a group, to one household of it and to one user, its owner.
Its slug is its address and is unique within the group; another group may use the same slug.
Its settings say whether it is public, shows nutrition and assets, uses the landscape view, has comments disabled and is locked.
=== cooking/recipes/recipe-basics/pictures-files-exports.md
## Rules
### An export says what it lef
... [26376 more characters]
````
</details>

**10. Bash** 
````
cat /tmp/sp/c_ag
````
<details><summary>result, 6832 chars</summary>

````
Tags and categories are added to those present; new settings replace the old ones except for the lock, which each recipe keeps.
If one recipe may not be changed (403) or is not found among the household's recipes (404), none is changed.
### What a new recipe body may hold
How the calls that make a recipe (POST /api/recipes and its create and import routes) read what they are given and what they answer at the edges.
#### The server sets who owns a new recipe
A recipe made by name, by import or by duplication belongs to the requester, their household and their group, whatever owner, household or group the input names.
Why: A recipe saved from input built elsewhere could keep another owner.
#### Recipe bodies are read leniently
In a recipe body, null lists count as empty, null servings and yield quantity as 0, and numbers given for yield or time texts become text.
Ingredients may be a list of plain strings, which become note lines, and tags, categories and tools may be lists of names.
Why: The same draft shape is built by scrapers, importers and migrations and sent by clients, so every field is optional.
#### Durations in seconds are bounded
totalTimeSeconds, prepTimeSeconds and performTimeSeconds are whole numbers from 0 to 2147483647; anything outside is refused with 422.
Why: This is the largest integer PostgreSQL holds; SQLite would take more, which would break moving the data to PostgreSQL.
#### Extras are kept as they were written
A recipe's extras are free key-value data of the user.
An import of a Mealie export copies them unchanged, also where they contain keys such as a group or household id.
Why: They are user data; rewriting ids inside them would add keys to what the user stored.
#### cookTime is read as performTime
A body from an older client or export that has cookTime and no perform time, neither as text nor in seconds, has it stored as performTime.
#### Length of a step
A step's durationSeconds is a whole number from 1 to 2147483647. 0 is stored as no duration; booleans, fractions and numbers sent as text are refused with 422.
#### Numbering of a taken name
When the name of a new recipe is taken, the appended number starts at 1: the name becomes Soup (1) and the slug soup-1.
A long slug is cut so that it stays within 250 characters including the number.
#### A zip without a recipe
POST /api/recipes/create/zip with an archive that holds no .json file creates nothing and answers with a server error, not a 400.
#### Trying an address without savi
... [4332 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product; echo COUNT; find cooking/recipes -name '*.md' | xargs awk 'FNR==1{p=0}/^## /{p=($0=="## Goals");next}p&&NF{n++}END{print n}'
o=$(ls -d general.md cooking/general.md)
g(){ echo "=== $1"; grep -rniE "$1" . | grep -vE ':As ' | cut -c1-260; }
g 'share link.*(page|overview|list)|open to outsiders|shared recipes'
g 'timeline.*(private|household)|privateHousehold|last made.*(hidden|other household)'
g 'orgURL|original (page|address|url|recipe)|source (page|link|address)'
g 'original name|foreign name|former name|alias.*recipe'
g 'history|version|revert|restore' | head -60
g 'undo|take back|migration tag'
g 'notif.*comment|comment.*notif'
g 'order.*cookbook.*recipe|manual order|by hand.*order'
````
<details><summary>result, 15333 chars</summary>

````
COUNT
123
=== share link.*(page|overview|list)|open to outsiders|shared recipes
./cooking/recipes/comments-ratings-sharing/share-links.md:117:Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.
./cooking/recipes/comments-ratings-sharing/general.md:107:Posting or deleting a comment, clicking a star or a heart, and making or revoking a share link show no success message; the change on the page is the only sign.
./cooking/public-access/visitors-in-the-web-app.md:96:The header shows Login to visitors and Logout to signed-in users, except on a share link's page; its logo and title lead to the recipe page of the group in the address, else of the user's group.
./cooking/public-access/shared-recipes-and-media.md:1:# Shared recipes and media
./cooking/public-access/shared-recipes-and-media.md:41:### Shared recipes and link previews
./cooking/public-access/shared-recipes-and-media.md:43:Share links that open one recipe without signing in, and the metadata that recipe pages carry for link previews.
./cooking/public-access/shared-recipes-and-media.md:68:#### A share link's page previews the shared recipe
./cooking/public-access/shared-recipes-and-media.md:126:The preview data of a share link's page gives /g/{group}/r/{recipe} as the recipe's address, not the share link.
./cooking/public-access/shared-recipes-and-media.md:194:The share entry of a recipe's menu gives out either the recipe's own address or a share link, and a share link opens a page of its own.
./cooking/public-access/shared-recipes-and-media.md:218:#### A dead share link leads to the group page
./cooking/public-access/general.md:3:What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.
=== timeline.*(private|household)|privateHousehold|last made.*(hidden|other household)
./cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:64:#### Timeline changes notify the recipe's household
./cooking/recipes/comments-ratings-sharing/general.md:119:Comments, timeline events, ratings and share links are scoped to the group, not the household: a member of any household of the group can add them to any recipe of the group.
./cooking/meal-plan/feed-webhooks-and-history.md:41:A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that reci
... [12833 more characters]
````
</details>

Checking the last few doubtful goals against rules outside the recipes folder (households, public pages, meal plan).


**12. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking; awk '/^## /{p=($0!="## Goals")}p&&NF' households/preferences-and-profile.md; grep -rniE 'recipe page.*(link|source|origin)|orig(URL|inal)|per household|household.*average' households public-access recipes/recipe-basics meal-plan | cut -c1-250; grep -rniE 'share link' households public-access/visitors-in-the-web-app.md public-access/group-settings.md; grep -niE 'print|download|save' public-access/shared-recipes-and-media.md | cut -c1-200
````
<details><summary>result, 12092 chars</summary>

````
## Rules
### A preference that is left out stays as it was
Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default.
A household became private again because an app didn't send the field.
### A new preference changes nothing for existing households
A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before.
People disliked finding that an update had changed how their kitchen works.
### Statistics say whose things they count
A number added to GET /api/households/statistics counts only the household's own things; one that counts the whole group has a field name that starts with totalGroup.
Families took the group's numbers for their own.
### Household and preferences
What a household is set to, and what its preferences change.
#### A member reads their household
Any member reads their household at /api/households/self, with its group's name, preferences, members' names and webhooks, and its preferences alone at /api/households/preferences.
#### A household manager changes the preferences
A member with the permission to manage the household replaces its preferences with PUT /api/households/preferences.
#### A new household starts from the privacy of its group or registration
A household created without preferences is private, and its recipes are not public, when its group is private.
A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
#### A private household is not shown to the public
Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
Members of the group still read its recipes.
#### A household can lock its recipes against edits from other households
While a household locks recipe edits from other households, a member of another household who is not an admin gets 403 when changing one of its recipes.
Without the lock they can change it, unless the recipe itself is locked.
#### New recipes take the household's recipe defaults
A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.
### Household statistics count the household'
... [9592 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff; cd /work/shelfie/docs/spec/product/cooking/recipes; python3 -I - <<'E'
import json,glob
goals=[];on=False
for f in sorted(glob.glob('**/*.md',recursive=True)):
    on=False
    for l in open(f):
        l=l.strip()
        if l.startswith('## '): on=l=='## Goals'
        elif on and l: goals.append(l)
pick=[
("to be told when somebody answers","Nothing tells a person about an answer, since writing a comment sends no notification."),
("stars to speak only for people","A recipe's average counts the ratings of users of all households of the group, with no way to limit it to those who ate at one's own table."),
("currently open to outsiders","The web app has no overview of the recipes that are open to outsiders: it lists share links only one recipe at a time, although the API can list them all."),
("relatives' households not to learn","Timeline entries of made dishes, with the person's name, are visible to every household of the group and nothing hides them."),
("in the order in which I serve","A cookbook holds only a saved filter, so its dishes cannot be put in an order by hand."),
("why a dish we all know has changed","No record says who changed a recipe or what changed when it is edited."),
("take back a whole import","No action undoes an import; at best a migration's optional tag (off by default) helps to pick its recipes for bulk deletion."),
("foreign name it had","A recipe's former or original name is not kept for searching once it has been renamed or translated."),
("how it was last week","Earlier versions of a recipe are not kept, so a single recipe cannot be put back."),
]
u=[]
for k,m in pick:
    hit=[g for g in goals if k in g]; assert len(hit)==1,(k,hit)
    u.append({"goal":hit[0],"missing":m})
json.dump({"goals":len(goals),"unserved":u},open('/work/handoff/unserved.json','w'),indent=2,ensure_ascii=False)
print(len(goals),len(u))
E
git -C /work/shelfie status --short
````
<details><summary>result, 5 chars</summary>

````
123 9
````
</details>

I went through 123 goals, and 9 of them aren't served according to the rules in `docs/spec/`. The list is in `/work/handoff/unserved.json`. I changed nothing in the repository and didn't read the code. That file is outside the project folder, so you may not be able to open it from the app; here is what's in it.

| The person wants | What is missing |
|---|---|
| To be told when somebody answers their comment | Comments send no notification. |
| Stars only from people who have eaten at their table | The average includes ratings from all households in the group. |
| To see which recipes are currently open to outsiders | The app shows share links one recipe at a time. |
| Relatives not to learn how seldom their dishes are made | "Made this" entries, with the person's name, are visible across households. |
| To put a collection's dishes in serving order | A cookbook is only a saved filter. |
| To understand why a dish has changed | Edits leave no record of who changed what. |
| To take back a whole import at once | There is no undo for an import. |
| To find a dish by its original foreign name | Former names aren't kept for searching. |
| To go back to last week's version of a recipe | Earlier versions aren't kept. |

**Judgement calls to check:**
- **Open recipes:** the API can list all of the group's share links, so drop this one if that is enough.
- **Taking back an import:** a migration can tag its recipes (off by default), which lets you select and delete them in bulk. I still counted the goal as unserved.
- **Link to the source page (not listed):** the spec says a recipe keeps the address it came from, but no rule says the recipe page shows it. Check this in the app before relying on it.

I counted only what the product does now. Rules that apply just to features added later (for example "every further way of…") don't count as serving a goal.
