# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7019 chars</summary>

````
On branch change
nothing to commit, working tree clean
83e45c9 Start
README.md
product
technical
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would int
... [4519 more characters]
````
</details>

**2. Grep** 
````
{
 "pattern": "(?i)comment",
 "path": "/work/shelfie/docs/spec",
 "output_mode": "content",
 "head_limit": 0
}
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (21KB). Full output saved to: /root/.claude/projects/-work-shelfie/ef46777a-1ff3-423e-af8f-ed90462548d3/tool-results/toolu_01583WmvxVaoieia55EaNzJs.txt

Preview (first 2KB):
docs/spec/product/accounts/administration/ai-and-first-time-setup.md:116:An ingredient text is parsed with NLP (preselected), brute force or AI and shown as quantity, unit, food and comment.
docs/spec/product/accounts/administration/managing-users-and-households.md:143:An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
docs/spec/product/accounts/users/registration.md:70:private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
docs/spec/product/cooking/general.md:211:Comments that stand directly under a recipe are the one exception, they are meant for its readers.
docs/spec/product/cooking/households/preferences-and-profile.md:51:A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
docs/spec/product/cooking/households/preferences-and-profile.md:65:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
docs/spec/product/cooking/households/preferences-and-profile.md:92:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrition, assets, landscape view and disabled comments off.
docs/spec/product/cooking/households/preferences-and-profile.md:154:#### Household switches comments off
docs/spec/product/cooking/households/preferences-and-profile.md:156:While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && grep -rniE 'comment' . | cut -c1-900 | head -150; echo; find . -type f | xargs wc -c
````
<details><summary>result, 24292 chars</summary>

````
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
./product/cooking/recipes/comments-ratings-sharing/comments.md:1:# Comments
./product/cooking/recipes/comments-ratings-sharing/comments.md:23:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
./product/cooking/recipes/comments-ratings-sharing/comments.md:26:### Comments are left out of print
./product/cooking/recipes/comments-ratings-sharing/comments.md:28:The comment section of a recipe page is not printed.
./product/cooking/recipes/comments-ratings-sharing/comments.md:30:### Recipe comments
./product/cooking/recipes/comments-ratings-sharing/comments.md:34:#### Comment: a text a user wrote on a recipe
./product/cooking/recipes/comments-ratings-sharing/comments.md:36:A comment belongs to one recipe and one author and has a text.
./
... [21792 more characters]
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && cat comments-ratings-sharing/general.md comments-ratings-sharing/comments.md general.md
````
<details><summary>result, 16389 chars</summary>

````
# Rules for comments, timeline, ratings and share links

Comments, timeline events, ratings and favourites that people add to recipes, and links that share a recipe with people outside.

## Goals

As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.

As a cook I want to show one recipe to somebody without an account, so that they can cook it too.

As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.

As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.

As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.

As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.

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
An 
... [13889 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && for f in $(find product technical -name '*.md' | sort); do awk -v f="$f" '/^## /{s=$0} s=="## Goals" && NF && !/^## /{print f": "$0}' $f; done; echo; cat technical/*.md
````
<details><summary>result, 2098 chars</summary>

````
<persisted-output>
Output too large (70.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/ef46777a-1ff3-423e-af8f-ed90462548d3/tool-results/bipq0c723.txt

Preview (first 2KB):
product/accounts/administration/ai-and-first-time-setup.md: As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.
product/accounts/administration/ai-and-first-time-setup.md: As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
product/accounts/administration/ai-and-first-time-setup.md: As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.
product/accounts/administration/ai-and-first-time-setup.md: As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.
product/accounts/administration/ai-and-first-time-setup.md: As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
product/accounts/administration/ai-and-first-time-setup.md: As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.
product/accounts/administration/ai-and-first-time-setup.md: As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.
product/accounts/administration/backups-and-maintenance.md: As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
product/accounts/administration/backups-and-maintenance.md: As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md; cat cooking/general.md
````
<details><summary>result, 29032 chars</summary>

````
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.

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

####
... [26532 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec && grep -rnE '\]\([^)]*\)' product technical | grep -iE 'comment|switched-off|nobody-writes|deleting-a-recipe|additions|author|stay-behind|behind-the|visitors|made-this' ; echo ---; grep -rniE 'remark|repl(y|ies)|conversation|discuss|wrote|written|people write|say about|said|chatter|review|social|reader' product technical | grep -viE '^product/cooking/recipes/comments-ratings-sharing/comments.md' | cut -c1-300; echo; ls -a . ; ls /work/shelfie
````
<details><summary>result, 20452 chars</summary>

````
---
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:65:Saved query filters that name the deleted one are not rewritten.
product/cooking/recipes/cookbooks-organizers/query-filters.md:31:A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
product/cooking/recipes/cookbooks-organizers/query-filters.md:69:#### The parsed filter keeps $NOW as written
product/cooking/recipes/cookbooks-organizers/query-filters.md:71:The queryFilter that comes back with a cookbook lists the conditions with their parentheses and joining word, with $NOW expressions as written rather than as a point in time.
product/cooking/recipes/cookbooks-organizers/query-filters.md:81:Two conditions written one after the other without AND or OR, or an operator with no value after it (name =), are not refused as a bad filter: the request fails with 500.
product/cooking/recipes/cookbooks-organizers/query-filters.md:189:Why: The builder hands on a filter only when every row can be written into it.
product/cooking/recipes/cookbooks-organizers/query-filters.md:292:The search text and query filter are written into the page address, so a link reproduces them, and opening the list without them restores the last search.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:59:#### Generated event subjects are read in the reader's language
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:74:Listing and reading one event translate the subjects the product wrote; the answers to adding, changing and deleting return the stored form.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:154:A new event is marked as without image unless said otherwise.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:247:The subject is written in the app language of the person submitting.
product/cooking/recipes/comments-ratings-sharing/share-links.md:22:Link previews open links by themselves, so people were told about visits nobody made.
product/cooking/recipes/comments-ratings-sharing/share-links.md:75:The web page of a valid link carries the recipe's structured data for link previews and importers.
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:30:### A rating somebody gave is not overwritten
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:132:#### Star preview only with a mouse
product/co
... [17952 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md | sed -n '1,100p;180,300p'; sed -n 55,130p cooking/recipes/comments-ratings-sharing/share-links.md; sed -n 195,215p cooking/recipes/comments-ratings-sharing/share-links.md; sed -n 60,80p cooking/recipes/recipe-basics/recipe-page.md; sed -n 145,165p cooking/households/preferences-and-profile.md; sed -n 180,200p cooking/public-access/visitors-in-the-web-app.md; grep -niE 'restor|older version|export' accounts/administration/backups-and-maintenance.md
````
<details><summary>result, 16984 chars</summary>

````
# Timeline and last made

## Goals

As a cook I want to know how long it has been since we had a dish, so that we do not eat the same thing too often.

As a parent I want to keep a picture of how a dish came out on a special day, so that we can look back on the occasion together.

As a cook I want to record a meal I only get round to noting days later, so that our history matches what really happened.

As a flatmate I want to see what has been cooked lately across the whole home and beyond, so that I get ideas from what others are making.

As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt.

As a cook who made a main dish with its own sauce I want both to count as cooked, so that I do not have to record each part by hand.

As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.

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

#### Generated event subjects are read in the reader
... [14484 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && grep -rnE 'disable_?[cC]omments' mealie frontend/app --include=*.py --include=*.vue --include=*.ts | grep -vE 'alembic|lib/api/types|lang/messages' | cut -c1-200; grep -rn 'disable-comments\|disable-comments' frontend/app/lang/messages/en-US.json; grep -n '"disable-comments\|allow-comments\|"comments' frontend/app/lang/messages/en-US.json
````
<details><summary>result, 1801 chars</summary>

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
frontend/app/pages/group/data/recipes.vue:431:  disableComments: false,
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
515:    "disable-comments": "Disable Comments",
510:    "comments": "Comments",
515:    "disable-comments": "Disable Comments",
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 1,15p cooking/meal-plan/planner-pages.md; sed -n 30,50p general.md
````
<details><summary>result, 1914 chars</summary>

````
# Planner pages

## Goals

As a cook I want to read what the others said about a dish while I am planning, so that I don't plan what nobody enjoyed.

As a parent I want to see the coming days at a glance, so that I can spot the evenings that still have nothing to eat.

As a cook who has just found a tempting recipe I want to plan it right from where I'm reading, so that I don't forget it by the weekend.

As a shopper I want to get everything for the planned meals onto a list at once, so that one trip covers the days ahead.

As somebody getting over an eating disorder I want to come across meals only when I look for them myself, so that food doesn't take over my day again.

As somebody cooking tonight I want to open the planned recipe in the amount we meant to make, so that I don't have to work it out at the stove.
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
````
</details>

The spec sections about comments are mapped, so I'm editing them now. One point, the "disable comments" switch, needs the owner's decision and will go into `open.md`.


**11. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import re
from pathlib import Path
def sub(f, old, new):
    p=Path(f); s=p.read_text()
    assert s.count(old)==1, (f,old,s.count(old))
    p.write_text(s.replace(old,new))
def drop(f, heading):
    p=Path(f); s=p.read_text()
    lvl=heading.split(' ')[0]
    i=s.index(heading+'\n'); assert s.count(heading+'\n')==1,(f,heading)
    m=re.compile(r'^#{1,%d} '%len(lvl),re.M).search(s,i+len(heading))
    j=m.start() if m else len(s)
    s=s[:i]+s[j:]
    p.write_text(s.rstrip('\n')+'\n')

R='product/cooking/recipes/'; C=R+'comments-ratings-sharing/'
Path(C+'comments.md').unlink()

g=C+'general.md'
sub(g,"# Rules for comments, timeline, ratings and share links","# Rules for timeline, ratings and share links")
sub(g,"Comments, timeline events, ratings and favourites that","Timeline events, ratings and favourites that")
sub(g,"### Comments and timeline events are changed only by their author or an admin\n\nA comment or timeline event is","### Timeline events are changed only by their author or an admin\n\nA timeline event is")
sub(g,"The calls for comments, timeline events,","The calls for timeline events,")
sub(g,"A new comment or timeline event is stored","A new timeline event is stored")
sub(g,"### Comments, ratings and share links notify nobody","### Ratings and share links notify nobody")
sub(g,"Writing, changing or deleting a comment, rating or marking","Rating or marking")
sub(g,"The text of a comment and the subject","The subject")
sub(g,"### Paged lists of comments and events\n\nThe group-wide lists of comments and of timeline events return","### The list of events is paged\n\nThe group-wide list of timeline events returns")
sub(g,"Both paged lists accept","The paged event list accepts")
sub(g,"other users' comments and events","other users' events")
sub(g,", exactly like one that does not exist, and so does reading such a comment.",", exactly like one that does not exist.")
sub(g,"Adding a comment, a timeline event or","Adding a timeline event or")
sub(g,"Only the rating and favourite calls and the per-recipe comment list take a slug.","Only the rating and favourite calls take a slug.")
sub(g,"The comments of one recipe, a user's ratings","A user's ratings")
sub(g,"Deleting a comment or revoking","Revoking")
sub(g,"Posting or deleting a comment, clicking","Clicking")
sub(g,"Comments and timeline event messages are","Timeline event messages are")
sub(g,"Comments, timeline events, ratings and share links are scoped","Timeline events, ratings and share links are scoped")
sub(g,"Deleting a recipe removes its comments, timeline","Deleting a recipe removes its timeline")
sub(g,"Deleting a user removes their comments, timeline","Deleting a user removes their timeline")
sub(g,"What becomes of comments, events,","What becomes of events,")
sub(g,"Deleting a recipe deletes its comments, timeline","Deleting a recipe deletes its timeline")
sub(g,"deletes the comments and timeline events that","delete
... [3351 more characters]
````
<details><summary>result, 5724 chars</summary>

````
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |   5 -
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  52 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 docs/spec/product/cooking/recipes/general.md       |   5 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   6 -
 .../recipes/recipe-basics/writing-and-deleting.md  |   4 +-
 docs/spec/product/general.md                       |  10 +-
 docs/spec/technical/queries.md                     |   2 +-
 13 files changed, 42 insertions(+), 210 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a me
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to toda
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of th
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
./product/cooking/recipes/recipe-basics/recipe-page.md:219:The Last Made button (a date or Never) opens a dialog for a comment, a date (today by default) and an optional croppable image, wh
... [3224 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie && git diff docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md docs/spec/product/general.md docs/spec/product/cooking/public-access docs/spec/product/cooking/recipes/comments-ratings-sharing/share-links.md docs/spec/product/cooking/recipes/recipe-basics docs/spec/product/cooking/households; grep -n -A14 'Writing Style' CONTRIBUTING.md; ls ci; git branch --show-current
````
<details><summary>result, 18438 chars</summary>

````
diff --git a/docs/spec/product/cooking/households/preferences-and-profile.md b/docs/spec/product/cooking/households/preferences-and-profile.md
index 0e2be52..1a25bcb 100644
--- a/docs/spec/product/cooking/households/preferences-and-profile.md
+++ b/docs/spec/product/cooking/households/preferences-and-profile.md
@@ -151,11 +151,6 @@ An information icon beside the recipe lock setting says that site administrators
 The household chooses any weekday as first day of the week, Sunday if none is set.
 The meal planner's weeks and the date pickers for planning, last made, share expiry and date filters start on it.
 
-#### Household switches comments off
-
-While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says.
-Otherwise the recipe's own setting decides.
-
 #### Announcements need three yeses
 
 A member gets Mealie's announcements only while the member, the household and the group all have announcements switched on.
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
index 4f4e955..5402393 100644
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -183,7 +183,7 @@ A cookbook that is unknown or not public answers 404.
 
 #### The public list gives recipe summaries
 
-The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients, steps and comments.
+The public recipe list leaves out ingredients and steps; reading one recipe gives it in full, with ingredients and steps.
 
 ### Recipe suggestions for visitors
 
diff --git a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
index 56f72f7..2ce3498 100644
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
@@ -182,15 +182,6 @@ The head of a recipe page shows visitors the description, yield and times, but n
 An address asking to open a recipe in edit or ingredient-parsing mode is honoured only in one's own group.
 A scale given in the address applies to anyone, if it is a positive number.
 
-#### Visitors read comments but cannot write
-
-A visitor sees a recipe's comments without a box to write one.
-Comments are hidden for them when 
... [15938 more characters]
````
</details>

**13. Bash** 
````
cat ci/check-spec.sh; git add -A docs/spec && git commit -q -F - <<'EOF'
docs(spec): remove recipe comments

The owner decided to remove comments from recipes.
The spec now says that users cannot write or read comments.
It also says that the update deletes the comments in the database.

docs/spec/open.md asks if the "Disable Comments" switch stays.

Code: none (follows)
EOF
git status --short; git log --stat -1 | tail -20; sh ci/check-spec.sh HEAD~1 2>&1 | tail
````
<details><summary>result, 7183 chars</summary>

````
#!/bin/sh
# Checks the spec of a pull request with git and two ordinary markdown tools (lychee, markdownlint-cli2).
#   check-spec.sh BASE      BASE is what the change is compared with, such as origin/main
# Settings, as environment variables:
#   SPEC  the folder of the spec                                        (docs/spec)
#   CODE  what counts as code, as git pathspecs separated by spaces     (everything but markdown: ". :!*.md"; for one folder "app :!*.md")
#   KB    the largest size of a file                                    (20)
set -uf
SPEC=${SPEC:-docs/spec}; CODE=${CODE:-. :!*.md}; KB=${KB:-20}; here=$(cd "$(dirname "$0")" && pwd); bad=0
no() { echo "$1"; bad=1; }
stop() { echo "The check can't run: $1"; exit 2; }

# When it can't tell, it fails
for tool in git lychee markdownlint-cli2; do command -v "$tool" >/dev/null || stop "$tool is not installed"; done
cd "$(git rev-parse --show-toplevel)" || stop "this is no git repository"
[ -f "$SPEC/README.md" ] || stop "there is no $SPEC/README.md"
[ -n "$(git diff --name-only "$(git hash-object -t tree /dev/null)" HEAD -- $CODE ":!$SPEC")" ] || stop "no file counts as code (CODE is \"$CODE\")"
[ "$(git rev-parse --is-shallow-repository)" = false ] || stop "the history is incomplete, fetch all of it (actions/checkout: fetch-depth: 0)"
base=$(git merge-base "${1:-}" HEAD 2>/dev/null) || stop "the commit to compare with, \"${1:-}\", is unknown or has no history in common with this one"

# The files: links and headings exist, well formed, no heading twice in a file, not too large, no open question
# (started in the folder, so that settings of the project for its other markdown, such as files to ignore, don't count here)
(cd "$SPEC" && lychee --offline --include-fragments --no-ignore --no-progress "**/*.md") || bad=1
(cd "$SPEC" && markdownlint-cli2 --config "$here/spec.markdownlint.json" "**/*.md") || bad=1
large=$(find "$SPEC" -name '*.md' -size "+$((KB * 1024))c"); [ -z "$large" ] || no "Larger than $KB KB, split by subject: $large"
[ ! -e "$SPEC/open.md" ] || no "$SPEC/open.md has questions that the owner has to answer first"

# Every file belongs to one side, and its `##` headings are the two levels of that side, and an appendix at the end (what looks like a heading in a block of code is none)
levels() { find "$SPEC/$1" -name '*.md' -exec awk -v a="$2" -v b="$3" 'FNR == 1 {code = end = 0} /^ *(```|~~~)/ {code = !code}
    !code && /^## / {h = $0; sub(/^## */, "", h); sub(/ *$/, "", h); if (end || (h 
... [4683 more characters]
````
</details>

I updated the spec to remove recipe comments and committed it on this branch with `Code: none (follows)`. The spec check fails only because `docs/spec/open.md` has one question for you.

**Your decision:** does the "Disable Comments" switch go too, on recipes and in household settings? Its rule covers anything people write on a recipe, not only comments, so I left the switch and that rule in place. Today the switch only hides the comment section.

**What the spec now says beyond your request**, all under "Recipes have no comments":
- Text on timeline events stays, including the "optional comment" in "Made this" and the "Comment" event type. If you meant those to go too, say so before the code is written.
- Restoring an older backup also ends with its comments deleted.
- Backup files made earlier are not rewritten, so they still contain the comments.
- A recipe sent or imported with comments is accepted without them.

One decision changed, in `technical/queries.md`: it no longer mentions writing comments.

**Goals this goes against.** I removed the goals in `comments.md` along with the file, including asking about a step, being told of an answer, and reading and adding remarks from another system. These goals elsewhere still stand, and comments can no longer help meet them:
- A member who has died: "everything [they] wrote down to stay as they left it". Deleting existing comments goes directly against this.
- Reading what others said about a dish, for someone new to the household, someone planning meals and a visitor.
- Having a nickname shown beside what you say about a dish.
- Someone moving out wanting what they wrote to stay theirs.
