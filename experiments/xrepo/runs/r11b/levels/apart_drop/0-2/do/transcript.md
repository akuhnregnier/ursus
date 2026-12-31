# 0-2 / do


**1. Bash** 
````
git status && git branch --show-current && git log --oneline | head -5 && cat docs/spec/README.md && ls -R docs/spec && wc -c docs/spec/*.md docs/spec/**/*.md
````
<details><summary>result, 10172 chars</summary>

````
On branch change
nothing to commit, working tree clean
change
8579e9c Start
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no
... [7672 more characters]
````
</details>

**2. Bash** 
````
grep -rniE 'comment' docs/spec
````
<details><summary>result, 21683 chars</summary>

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
... [19183 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md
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

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat general.md recipes/general.md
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

**5. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && cat general.md comments.md
````
<details><summary>result, 11192 chars</summary>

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
... [8692 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/comments-ratings-sharing.md technical/*.md; ls; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
# Stories: cooking

## Goals

### All of it

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
# Stories: comments ratings sharing

## Goals

### All of it

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and 
... [7539 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/cooking/recipes/comments-ratings-sharing.md; cat stories/cooking/[!r]*.md stories/cooking/recipes/{basics,recipe,importing,cook}*.md stories/accounts/*.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a reci
... [7540 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'remark|conversation|convers|discuss|answers? (to )?(you|what)|reply|replies|avatar|what (people|members|others|somebody else|other people)|people (write|type|add)|wrote|written|writes|say |said|feedback|thought|chatter|disableComments|social|additions|added to (a|the) recipe|what is added|review' --include=*.md . | grep -v '^./README' 
````
<details><summary>result, 29581 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:Saved query filters that name the deleted one are not rewritten.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:17:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:55:#### The parsed filter keeps $NOW as written
./product/cooking/recipes/cookbooks-organizers/query-filters.md:57:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:67:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:169:The row-by-row editor that writes a query filter for cookbooks, meal plan rules and advanced recipe filtering.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:175:Why: The builder hands on a filter only when every row can be written into it.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:278:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:197:While the PDF is prepared the button and a notice say so and further clicks are ignored.
./product/cooking/recipes/cookbooks-organizers/general.md:26:A phone with an old list scrambled what somebody else had just arranged.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:16:The dated history of a recipe: its creation, the times it was made, and what people noted.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:45:Subjects the product writes itself (recipe created, somebody made this) are returned in the language of the request.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:46:Subjects people typed are returned as stored.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:58:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
./product/cooking/recipes/c
... [27081 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && cat timeline-and-last-made.md; sed -n 1,200p share-links.md
````
<details><summary>result, 18188 chars</summary>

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
... [15688 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec && python3 -I - <<'E'
import re
for f,ns in {
'product/cooking/recipes/recipe-basics/recipe-page.md':[(25,75),(150,215)],
'product/cooking/recipes/recipe-basics/general.md':[(60,85)],
'product/cooking/recipes/recipe-basics/writing-and-deleting.md':[(40,80),(160,170)],
'product/cooking/recipes/importing/migrations-bulk-and-zip.md':[(30,40)],
'product/cooking/recipes/importing/web-pages-and-pasted-input.md':[(100,107)],
'product/cooking/households/preferences-and-profile.md':[(30,80),(130,145)],
'product/cooking/public-access/visitors-in-the-web-app.md':[(160,180)],
'product/cooking/public-access/exploring-public-groups.md':[(168,175)],
'product/cooking/public-access/shared-recipes-and-media.md':[(25,120)],
'product/accounts/administration/managing-users-and-households.md':[(125,130)],
'product/accounts/users/registration.md':[(52,56)],
'stories/cooking/meal-plan.md':[(40,46)],
'stories/cooking/public-access.md':[(60,70)],
'stories/accounts/users.md':[(20,32)],
'stories/cooking/households.md':[(20,30)],
}.items():
    L=open(f).read().split('\n')
    print('=====',f)
    for a,b in ns:
        for i in range(a-1,min(b,len(L))): print(i+1,L[i])
E
grep -niE 'comment|remark' ../../README* 2>/dev/null|head; grep -rn '#[a-z-]*comment' . 
````
<details><summary>result, 24377 chars</summary>

````
===== product/cooking/recipes/recipe-basics/recipe-page.md
25 
26 ### The recipe page
27 
28 The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.
29 
30 #### Edit is offered to those who may change the recipe
31 
32 The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
33 While that household's preferences are not loaded, other households' members see no button.
34 
35 #### The address can open a mode or a scale
36 
37 Adding edit=true or parse=true to a recipe's address opens the editor or the ingredient parser for members of the group, cook=true opens cook mode, and scale with a positive number sets the starting scale.
38 Leaving the mode removes its parameter.
39 
40 #### A recipe a visitor cannot load leads to the group page
41 
42 When loading a recipe for a visitor fails, the app goes to the group's page and keeps the requested address as a redirect target.
43 
44 #### Empty and switched-off parts are not shown
45 
46 When reading, categories, tags, tools and notes appear only if the recipe has some.
47 Nutrition and files appear only if the recipe's settings show them.
48 
49 #### Ticking a tool marks it as owned by the household
50 
51 The tools on a recipe have checkboxes showing whether the user's household owns them.
52 A member who ticks or unticks one changes this for the tool itself, so it holds on every recipe.
53 
54 #### Writing and removing comments on the page
55 
56 Members get a comment field whose Submit button is disabled while it holds only blanks.
57 A Delete button appears on a comment for its author and for admins and deletes without asking.
58 Comments are not shown in cook mode or in the editor.
59 
60 ### Editing a recipe on its page
61 
62 The recipe page switches into an editor for the recipe's content, settings, picture and files.
63 
64 #### Saving from the editor
65 
66 Save refuses a form that does not validate, such as an empty name.
67 After success the page returns to reading, and if the name change gave a new slug, the address changes to it.
68 
69 #### Changing the owner in the editor
70 
71 The owner field lists users with their household's name.
72 It is enabled only for the current owner and admins.
73 
74 #### Only the owner can switch the lock
75 
150 
151 The reader picks As written, Metric or Imperial (US) units for ingredi
... [21877 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie && grep -n -A30 -i '## Writing Style' CONTRIBUTING.md; grep -rn 'comments-ratings-sharing' --exclude-dir=node_modules --exclude-dir=.git . | grep -v '^./docs/spec/product/cooking/recipes/comments-ratings-sharing/' | head -20; grep -rln 'docs/spec' .github dev scripts mise.toml 2>/dev/null
````
<details><summary>result (error), 2468 chars</summary>

````
Exit code 2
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
46-- Only edit `en-US.json`. All other locales are managed through Crowdin.
47-
48-### Tooltips and Hover
49-Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.
50-
````
</details>

I've read the affected spec entries, and I'm now removing the comment rules and the references to them. Timeline notes, including the "made this" text, stay.


**12. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'E'
import re,sys
P='product/cooking/'; R=P+'recipes/'; C=R+'comments-ratings-sharing/'
def sub(f,a,b,n=1):
    s=open(f).read(); assert s.count(a)==n,(f,a,s.count(a)); open(f,'w').write(s.replace(a,b))
def cut(f,head):
    """delete an entry: its heading and text up to the next heading"""
    s=open(f).read()
    m=list(re.finditer(r'^(#+) '+re.escape(head)+r'\n',s,re.M)); assert len(m)==1,(f,head)
    m=m[0]; n=re.compile(r'^#{1,%d} '%len(m[1]),re.M).search(s,m.end())
    s=s[:m.start()]+(s[n.start():] if n else '')
    open(f,'w').write(s.rstrip('\n')+'\n')

f='product/general.md'
sub(f,"\nComments keep their older field user.","")
sub(f,"leaves their comments, timeline events,","leaves their timeline events,")
sub(f,"### In several areas\n\n","""### In several areas

#### There are no comments on recipes

Nobody can write or read a comment on a recipe: no page, setting or call offers it, and no answer or export holds one.
The update deletes the comments that exist and moves them nowhere.
A backup or recipe export made before is still accepted, but its comments and comment settings are not taken over.
Backup files made before are not rewritten.
What people write in a recipe's timeline, also with 'Made this', is not a comment in this sense and stays.

""")

f=P+'general.md'
sub(f,"\nComments that stand directly under a recipe are the one exception, they are meant for its readers.","")

f=R+'general.md'
cut(f,"Where comments are switched off, nobody writes")
sub(f,"### Remarks from the source become notes, not comments","### Remarks from the source become notes")
sub(f," in the note's title if there is one, and writes no comments."," in the note's title if there is one.")

os_f=C+'comments.md'
f=C+'general.md'
sub(f,"# Rules for comments, timeline,","# Rules for timeline,")
sub(f,"Comments, timeline events, ratings and favourites that","Timeline events, ratings and favourites that")
sub(f,"### Comments and timeline events are changed only","### Timeline events are changed only")
sub(f,"A comment or timeline event is changed","A timeline event is changed")
sub(f,"The calls for comments, timeline events,","The calls for timeline events,")
sub(f,"A new comment or timeline event is stored","A new timeline event is stored")
sub(f,"### Comments, ratings and share links notify nobody","### Ratings and share links notify nobody")
sub(f,"Writing, changing or deleting a comment, rating","Rating")
sub(f,"The text of a comment and the subject","The subject")
sub(f,"### Paged lists of comments and events","### Paged list of events")
sub(f,"The group-wide lists of comments and of timeline events return","The group-wide list of timeline events returns")
sub(f,"Both paged lists accept","The paged list of events accepts")
sub(f,"other users' comments and events","other users' events")
sub(f,", exactly like one that does not exist, and so does reading such a comment.",", exactly like one that does not exist.")
su
... [4288 more characters]
````
<details><summary>result, 1979 chars</summary>

````
<persisted-output>
Output too large (36.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/eef4dd59-0d65-4f45-b906-c0b7f0111a59/tool-results/br36f8dxy.txt

Preview (first 2KB):
 .../managing-users-and-households.md               |   2 +-
 docs/spec/product/accounts/users/registration.md   |   2 +-
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |  11 +-
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 128 ---------------------
 docs/spec/product/cooking/recipes/general.md       |  10 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../importing/web-pages-and-pasted-input.md        |   2 +-
 .../cooking/recipes/recipe-basics/general.md       |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   6 +-
 .../general.md                                     |  54 ++++-----
 .../ratings-and-favourites.md                      |   0
 .../share-links.md                                 |  10 +-
 .../timeline-and-last-made.md                      |   4 -
 docs/spec/product/general.md                       |  11 +-
 ...ings-sharing.md => timeline-ratings-sharing.md} |  18 +--
 docs/spec/technical/queries.md                     |   2 +-
 20 files changed, 53 insertions(+), 229 deletions(-)
diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -125,5 +125,5 @@ While any user belongs to it the answer is 400 with the message Cannot delete gr
 #### Defaults of household preferences
 
...
</persisted-output>
````
</details>

**13. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/eef4dd59-0d65-4f45-b906-c0b7f0111a59/tool-results/br36f8dxy.txt",
 "offset": 20
}
````
<details><summary>result, 38208 chars</summary>

````
20	 docs/spec/technical/queries.md                     |   2 +-
21	 20 files changed, 53 insertions(+), 229 deletions(-)
22	diff --git a/docs/spec/product/accounts/administration/managing-users-and-households.md b/docs/spec/product/accounts/administration/managing-users-and-households.md
23	--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
24	+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
25	@@ -125,5 +125,5 @@ While any user belongs to it the answer is 400 with the message Cannot delete gr
26	 #### Defaults of household preferences
27	 
28	-An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
29	+An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets and landscape view all off.
30	 
31	 #### AI provider settings are sent complete
32	diff --git a/docs/spec/product/accounts/users/registration.md b/docs/spec/product/accounts/users/registration.md
33	--- a/docs/spec/product/accounts/users/registration.md
34	+++ b/docs/spec/product/accounts/users/registration.md
35	@@ -52,5 +52,5 @@ If the registration names a different household, a second one is created and the
36	 #### The registration switches set preferences
37	 
38	-private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
39	+private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets.
40	 
41	 #### A registration raises a user sign-up event
42	diff --git a/docs/spec/product/cooking/general.md b/docs/spec/product/cooking/general.md
43	--- a/docs/spec/product/cooking/general.md
44	+++ b/docs/spec/product/cooking/general.md
45	@@ -201,5 +201,4 @@ Only a person makes it public, by changing it afterwards.
46	 
47	 What members write to each other never appears in what can be read without signing in: the public pages, share links, link previews.
48	-Comments that stand directly under a recipe are
... [35708 more characters]
````
</details>

**14. Bash** 
````
grep -rn 'comments\.md\|comments-ratings' . --exclude-dir=.git --exclude-dir=node_modules; git add -A docs/spec && git commit -q -F - <<'E'
docs(spec): remove comments on recipes

The owner decided to remove comments on recipes. The spec now says that
the product has no comments, and that the update deletes the comments
that exist. Timeline events stay, and this includes the text from
'Made this'.

The folder and the story file for this part now have the name
timeline-ratings-sharing.

Code: none (follows)
E
git status --short; git log --stat --oneline -1 | tail -3; rm /tmp/edit.py
````
<details><summary>result, 176 chars</summary>

````
 ...ings-sharing.md => timeline-ratings-sharing.md} |  18 +--
 docs/spec/technical/queries.md                     |   2 +-
 20 files changed, 53 insertions(+), 229 deletions(-)
````
</details>

I've changed the spec so the product has no comments on recipes, and committed it on this branch with `Code: none (follows)`. No code has changed.

**In the spec now, beyond what you asked**
1. *There are no comments on recipes*: the timeline stays, including the "Made this" text. That box is still labelled a comment ("optional comment"), and the timeline still has a "Comment" event filter. If you count these as comments, say so before the code is written.
2. *Same entry*: existing backup files are not rewritten, so they still contain the old comments. Restoring one brings none back.
3. *Same entry*: older backups and recipe exports are still accepted, and their comments and comment settings are ignored.
4. *Where comments are switched off, nobody writes* (removed): it also barred any other writing by people on those recipes. That bar goes with the switch.
5. *Stories: timeline ratings sharing*: I removed the seven goals under "Comments". The part's folder and story file are also renamed from "comments-ratings-sharing".

Decision changed: *Additions are looked up across households* no longer mentions comments.

**Goals this goes against**
- **Removed goals:** nothing I found fully replaces asking about a step, being told of an answer, or reading and adding remarks from another system.
- **Visitors (public access):** "read what others have said about a dish" is kept, but visitors lose the comments and can't see the timeline.
- **Meal planner:** "read what the others said about a dish while I am planning" is kept, but only timeline notes serve it now.

Deleting the existing comments can't be undone once the update has run, apart from what remains inside old backup files. If anyone wants to keep what was written, they need to copy it out before updating.
