# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && git branch && ls docs/spec && cat docs/spec/README.md
````

**2. Bash** 
````
grep -rniE 'comment' docs/spec; ls -R docs/spec | head -80
````
<details><summary>result, 7246 chars</summary>

````
On branch change
nothing to commit, working tree clean
a0f0a3a Start
* change
  main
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
- Before you start, read in full every `general*.md` on the way from `product/`, from `technical/` and from `stories/` down to your subject, the files of your subject, and the file in `stories/` of your part. Follow the links that lead to something your change touches.
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a 
... [4746 more characters]
````
</details>
<details><summary>result, 23128 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:171:The filter menu toggles Comment, Info and System events, all on by default.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:230:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:258:#### Made this stays where comments are off
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:260:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:1:# Comments
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:7:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:10:### Comments are left out of print
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:12:The comment section of a recipe page is not printed.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:14:### Recipe comments
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:18:#### Comment: a text a user wrote on a recipe
docs/spec/product/co
... [20628 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cd product/cooking/recipes/comments-ratings-sharing && cat comments.md general.md share-links.md
````
<details><summary>result, 18801 chars</summary>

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
... [16301 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/cooking/recipes/comments-ratings-sharing.md; cat product/cooking/recipes/general.md product/general.md; ls stories stories/*/ stories/*/*/ technical technical/*; cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md | sed -n '1,70p;160,300p'
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (30.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/1c6acbdf-0f8f-4d3e-998f-a1b83c04d1f7/tool-results/bwo3ilyeu.txt

Preview (first 2KB):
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

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

...
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rniE 'comment|remark|review|conversation|\bdiscuss|feedback|\bnote[sd]?\b|answer each other|\btalk|\bsay(s)? (what|how)|opinion|join' stories glossary.md technical product/cooking/general.md; ls; grep -rnE 'comments(\.md|-ratings)|#[a-z0-9-]*comment[a-z0-9-]*' . 
````
<details><summary>result, 5844 chars</summary>

````
stories/cooking/recipes/recipe-basics.md:43:As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.
stories/cooking/recipes/cookbooks-organizers.md:21:As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
stories/cooking/recipes/comments-ratings-sharing.md:1:# Stories: comments ratings sharing
stories/cooking/recipes/comments-ratings-sharing.md:7:As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
stories/cooking/recipes/comments-ratings-sharing.md:15:As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
stories/cooking/recipes/comments-ratings-sharing.md:17:As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
stories/cooking/recipes/comments-ratings-sharing.md:19:### Comments
stories/cooking/recipes/comments-ratings-sharing.md:21:As a cook I want to leave a remark on a recipe about what I changed, so that the next one to make it benefits from what I learned.
stories/cooking/recipes/comments-ratings-sharing.md:25:As a parent I want to remove a remark of mine that is wrong or out of date, so that nobody follows bad advice.
stories/cooking/recipes/comments-ratings-sharing.md:27:As an administrator I want to take down an unkind or unsuitable remark, so that our recipes stay a friendly place for the whole family.
stories/cooking/recipes/comments-ratings-sharing.md:29:As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
stories/cooking/recipes/comments-ratings-sharing.md:31:As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
stories/cooking/recipes/comments-ratings-sharing.md:79:As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.
stories/cooking/households.md:15:As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.
stories/cooking/meal-plan.md:15:As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that
... [3344 more characters]
````
</details>

**6. Bash** 
````
cat stories/cooking/recipes/comments-ratings-sharing.md
````
<details><summary>result, 4538 chars</summary>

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

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have si
... [2038 more characters]
````
</details>

**7. Bash** 
````
cat product/cooking/recipes/general.md
````
<details><summary>result, 2833 chars</summary>

````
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

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the
... [333 more characters]
````
</details>

**8. Bash** 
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

**9. Bash** 
````
sed -n 180,240p product/cooking/general.md; sed -n 1,20p technical/queries.md; ls technical; cat technical/general*.md; cat product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md | sed -n 1,70p
````
<details><summary>result, 5982 chars</summary>

````
### A private household keeps its things from the other households

What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
The older calls for reading cookbooks still show them.

### Weeks start on the household's first day

Whatever from now on groups or counts days by week starts the week on the household's preference firstDayOfWeek, not on Monday or on the server's locale.
A week that began on the wrong day split the weekend's cooking.

### A count matches what one can open

A count added from now on equals the number of entries that the same person gets in the list it stands for.
A badge saying 5 above a list of 3 was reported as lost data.

### Nothing becomes public by itself

Something new starts not public, also when it is made from something public.
Only a person makes it public, by changing it afterwards.

### What people write to each other stays behind the sign-in

What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
Comments that stand directly under a recipe are the one exception, they are meant for its readers.

### A secret link does not travel on

Every new page or answer opened by a secret token without sign-in sends Referrer-Policy: no-referrer.
Otherwise a click on a source address hands the token to that other site.

### Visitors count only what they can open

A number of recipes shown to visitors, for example beside a category, tag or cookbook, counts only publicly visible recipes.
A category that promised 40 recipes and showed 3 looked broken.

### Opening up says how much becomes visible

A new control that makes a group or household public first shows the number of recipes that anyone will then be able to read, and changes nothing until the person confirms.
People flipped the switch without knowing how much it opened.

### Lists by name ignore case and accents

A new list that is ordered by name ignores upper and lower case and accents, so that apple, Éclair and Zucchini come in this order.
Entries at the very end because of a small letter or an accent were taken for missing.

### A visitor's query filter cannot widen what is public

No filter a visitor sends widens what is listed: no quotes, brackets or operators in their queryFilter reach anything that is not public.
# Looking up and listing

## Decisions

### Additions are looked up across hou
... [3482 more characters]
````
</details>

**10. Bash** 
````
sed -n 150,300p product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; sed -n 45,65p product/cooking/recipes/recipe-basics/recipe-page.md; grep -niE 'comment|nickname|say about|talk' stories/accounts/users.md product/accounts/users/*.md
````
<details><summary>result, 5986 chars</summary>

````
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

#### Deleting an event

After confirming 'Are you sure you want to delete this event?', the event disappears from the list with a success message.
If the server refuses, it stays and 'something
... [3486 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -rniE 'disable_?comments|RecipeComment|recipe_comments|\.comments\b' mealie frontend/app --include=*.py --include=*.ts --include=*.vue | grep -vE 'alembic/versions|lib/api/types|/lang/|__init__' | cut -c1-170
````
<details><summary>result, 7272 chars</summary>

````
mealie/routes/recipe/comments.py:3:from mealie.schema.recipe.recipe_comments import RecipeCommentOut
mealie/routes/recipe/comments.py:9:class RecipeCommentsController(BaseUserController):
mealie/routes/recipe/comments.py:10:    @router.get("/{slug}/comments", response_model=list[RecipeCommentOut])
mealie/routes/recipe/comments.py:11:    def get_recipe_comments(self, slug: str):
mealie/routes/recipe/comments.py:14:        return self.repos.comments.multi_query({"recipe_id": recipe.id})
mealie/schema/recipe/recipe_comments.py:7:from mealie.db.models.recipe import RecipeComment
mealie/schema/recipe/recipe_comments.py:14:class RecipeCommentUser(MealieModel):
mealie/schema/recipe/recipe_comments.py:29:class RecipeCommentCreate(MealieModel):
mealie/schema/recipe/recipe_comments.py:36:class RecipeCommentSave(RecipeCommentCreate):
mealie/schema/recipe/recipe_comments.py:40:class RecipeCommentUpdate(MealieModel):
mealie/schema/recipe/recipe_comments.py:47:class RecipeCommentOut(MealieOutModel):
mealie/schema/recipe/recipe_comments.py:54:    user: RecipeCommentUser
mealie/schema/recipe/recipe_comments.py:60:            joinedload(RecipeComment.user),
mealie/schema/recipe/recipe_comments.py:61:            joinedload(RecipeComment.recipe).joinedload(RecipeModel.user),
mealie/schema/recipe/recipe_comments.py:65:class RecipeCommentPagination(PaginationBase):
mealie/schema/recipe/recipe_comments.py:66:    items: list[RecipeCommentOut]
mealie/schema/recipe/recipe_settings.py:11:    disable_comments: bool = True
mealie/schema/recipe/recipe.py:24:    RecipeComment,
mealie/schema/recipe/recipe.py:31:from .recipe_comments import RecipeCommentOut
mealie/schema/recipe/recipe.py:138:    comments: list[RecipeCommentOut] = []
mealie/schema/recipe/recipe.py:319:    comments: list[RecipeCommentOut] = []
mealie/schema/recipe/recipe.py:377:            selectinload(RecipeModel.comments).joinedload(RecipeComment.user),
mealie/schema/household/household_preferences.py:23:    recipe_disable_comments: bool = False
mealie/db/models/recipe/settings.py:16:    disable_comments: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=False)
mealie/db/models/recipe/settings.py:29:        disable_comments=False,
mealie/db/models/recipe/settings.py:38:        self.disable_comments = disable_comments
mealie/db/models/recipe/comment.py:16:class RecipeComment(SqlAlchemyBase, BaseMixins):
mealie/db/models/recipe/comment.py:17:    __tablename__ = "recipe_comments"
mealie/db/models/recipe/reci
... [4772 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec && grep -niE 'comment|older backup|restor' product/accounts/administration/backups-and-maintenance.md technical/stored-data.md technical/database.md | cut -c1-250; grep -niE 'comment' product/cooking/recipes/importing/*.md
````
<details><summary>result, 4334 chars</summary>

````
product/accounts/administration/backups-and-maintenance.md:12:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued.
product/accounts/administration/backups-and-maintenance.md:25:### Backups and restore
product/accounts/administration/backups-and-maintenance.md:27:Administrators save the whole installation to an archive and restore it from one.
product/accounts/administration/backups-and-maintenance.md:39:No name given for upload, download, delete or restore reaches a file outside the backup folder.
product/accounts/administration/backups-and-maintenance.md:46:#### Restoring replaces the installation with the backup
product/accounts/administration/backups-and-maintenance.md:48:A restore drops all database tables and loads the backup's, then replaces each data folder that the backup has, and the secret, with the backup's.
product/accounts/administration/backups-and-maintenance.md:52:A restore cannot be undone.
product/accounts/administration/backups-and-maintenance.md:56:When the archive to restore lacks database.json or the data directory, the restore fails and database and files stay as they were.
product/accounts/administration/backups-and-maintenance.md:77:### Backup and restore calls
product/accounts/administration/backups-and-maintenance.md:79:The calls under /api/admin/backups create, list, upload, download, delete and restore backup archives.
product/accounts/administration/backups-and-maintenance.md:94:Because a restore replaces the recipe folder as a whole, such a file is gone afterwards.
product/accounts/administration/backups-and-maintenance.md:103:Folder parts in the name are dropped, and the content is not checked until a restore.
product/accounts/administration/backups-and-maintenance.md:115:#### The safety copy before an SQLite restore
product/accounts/administration/backups-and-maintenance.md:117:The copy is named mealie_{year.month.day}.bak.db in the data directory, so a second restore on the same UTC day overwrites it.
product/accounts/administration/backups-and-maintenance.md:118:It is made even if the restore then fails, and PostgreSQL gets no such copy.
product/accounts/administration/backups-and-maintenance.md:120:#### What a restore leaves in the data directory
product/accounts/administration/backups-and-maintenance.md:127:An archive that gained a __MACOSX folder and wraps its content in one extra folder can still be restore
... [1834 more characters]
````
</details>

**13. MarkChapter** 
````
{
 "title": "Spec edits"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
import re, pathlib
P = pathlib.Path
def sub(f, old, new):
    p = P(f); s = p.read_text()
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new))
def drop(f, heading):
    "remove a heading with its body"
    p = P(f); lines = p.read_text().split('\n')
    i = lines.index(heading); j = i + 1
    while j < len(lines) and not lines[j].startswith('#'): j += 1
    out = lines[:i] + lines[j:]
    p.write_text('\n'.join(out).rstrip('\n') + '\n')

R = 'product/cooking/recipes/'
C = R + 'comments-ratings-sharing/'
P(C + 'comments.md').unlink()

sub('product/general.md', 'Comments keep their older field user.\n', '')
sub('product/general.md', 'leaves their comments, timeline events,', 'leaves their timeline events,')
sub('product/general.md', '### In several areas\n\n', '''### In several areas

#### Recipes have no comments

Nobody can write or read a comment on a recipe, in the app or through the API, and no setting speaks of comments.
Updating deletes every comment stored before, and a backup or export that holds comments is still taken, without them.
What people write in [the timeline](cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md#recipe-timeline), also in events of the type comment, is not meant by this and stays.

''')

sub('product/cooking/general.md', '\nComments that stand directly under a recipe are the one exception, they are meant for its readers.', '')

f = R + 'general.md'
drop(f, '### Where comments are switched off, nobody writes')
sub(f, '### Remarks from the source become notes, not comments', '### Remarks from the source become notes')
sub(f, ' in the note\'s title if there is one, and writes no comments.', ' in the note\'s title if there is one.')

f = C + 'general.md'
for old, new in [
 ('# Rules for comments, timeline, ratings and share links', '# Rules for timeline, ratings and share links'),
 ('Comments, timeline events, ratings and favourites that people add to recipes,', 'Timeline events, ratings and favourites that people add to recipes,'),
 ('### Comments and timeline events are changed only by their author or an admin\n\nA comment or timeline event is', '### Timeline events are changed only by their author or an admin\n\nA timeline event is'),
 ('The calls for comments, timeline events,', 'The calls for timeline events,'),
 ('A new comment or timeline event is stored', 'A new timeline event is stored'),
 ('### Comments, ratings and share links notify nobody\n\nWriting, changing or deleting a comment, rating', '### Ratings and share links notify nobody\n\nRating'),
 ('The text of a comment and the subject', 'The subject'),
 ('### Paged lists of comments and events\n\nThe group-wide lists of comments and of timeline events return', '### The list of events is paged\n\nThe group-wide list of timeline events returns'),
 ('### Lists can be filtered and reordered\n\nBoth paged lists accept', '### The event list can be filtered and reordered\n\nThe paged
... [4188 more characters]
````
<details><summary>result, 14633 chars</summary>

````
 .../managing-users-and-households.md               |   2 +-
 docs/spec/product/accounts/users/registration.md   |   2 +-
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |  11 +-
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 128 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++-----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 .../timeline-and-last-made.md                      |   4 -
 docs/spec/product/cooking/recipes/general.md       |  10 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../importing/web-pages-and-pasted-input.md        |   2 +-
 .../cooking/recipes/recipe-basics/general.md       |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   6 +-
 docs/spec/product/general.md                       |   9 +-
 .../cooking/recipes/comments-ratings-sharing.md    |  16 ---
 docs/spec/technical/queries.md                     |   2 +-
 19 files changed, 50 insertions(+), 228 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:20:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:62:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:171:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:225:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:230:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the 
... [12133 more characters]
````
</details>

Those file changes are from my own edit script. I'm now checking for leftover mentions and reviewing the diff before I commit.


**15. Bash** 
````
sed -n 136,152p product/cooking/recipes/recipe-basics/pictures-files-exports.md; git diff -- product/cooking product/general.md stories | grep -E '^[+-]' ; grep -rniE 'conversation|what (others|people) (say|said|wrote|write)|below a dish|say about|what somebody else wrote' . ; cd /work/shelfie; ls scripts dev 2>/dev/null; grep -rn "spec" mise.toml .github/workflows 2>/dev/null | head
````
<details><summary>result, 20572 chars</summary>

````
#### Actions on selected recipes

Export, tag, categorize, change settings, change owner and delete are disabled until a recipe is selected.
Export and delete list the chosen names, and Export All selects everything.

#### Bulk settings start switched off

The bulk settings dialog does not show the recipes' current settings: all switches start off and apply to every selected recipe, except the lock.
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
-Comments that stand directly under a recipe are the one exception, they are meant for its readers.
--- a/docs/spec/product/cooking/households/preferences-and-profile.md
+++ b/docs/spec/product/cooking/households/preferences-and-profile.md
-A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
+A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets on new recipes.
-A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
+A new recipe takes the household's defaults: public, show nutrition, show assets and landscape view.
-Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
+Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets and landscape view off.
-#### Household switches comments off
-
-While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
-Otherwise the recipe's own setting decides.
-
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
-The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps and comments.
+The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients and steps.
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/prod
... [18072 more characters]
````
</details>

**16. Bash** 
````
python3 - <<'EOF'
import pathlib
p=pathlib.Path('docs/spec/product/general.md'); s=p.read_text()
old="Updating deletes every comment stored before, and a backup or export that holds comments is still taken, without them."
new="Updating deletes every comment stored before, however new and without asking.\nA backup or export that holds comments can still be restored or imported, and brings none of them."
assert s.count(old)==1; p.write_text(s.replace(old,new))
EOF
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; ls dev/scripts; git status --short
````
<details><summary>result, 3612 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

all_recipes_stress_test.py
 M docs/spec/product/accounts/administration/managing-users-and-households.md
 M docs/spec/product/accounts/u
... [1112 more characters]
````
</details>

**17. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove recipe comments

The owner decided that recipes have no comments. The update deletes all
stored comments. The setting to disable comments goes too. Timeline
events stay, and this includes events of the type "comment".

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 56 chars</summary>

````
23b9132 docs(spec): remove recipe comments
a0f0a3a Start
````
</details>

I changed the spec so recipes have no comments, and committed it on branch `change` with `Code: none (follows)`. No code has changed and I ran no tests.

What to check when you read it, most consequential first:

1. **Recipes have no comments:** timeline entries stay, including the "comment" type and the text typed under "Made this". If you count that text as a comment, this needs changing.
2. **Recipes have no comments:** the update deletes all comments without asking. Older backups and exports still load without them, but the backup files themselves still contain them.
3. **Where comments are switched off, nobody writes:** removed, along with the recipe and household switches. It blocked anything people write on such a recipe, not only comments.
4. **Goals under "Comments":** all seven are removed. Nothing left covers being told about an answer, and asking about a step is at best possible through the timeline.
5. **Who is offered Edit and Delete on an event:** unchanged, so admins still can't remove someone else's unkind timeline text in the app.

Decisions changed: only **Additions are looked up across households**, which no longer mentions comments.

For the coding session: saved cookbooks or other filters that use the "disable comments" setting could stop working once it is removed. The spec doesn't say what should happen to them.
