# 0-2 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && git branch -a
````
<details><summary>result, 9303 chars</summary>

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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject. Follow the links that lead to something your change touches.
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as i
... [6803 more characters]
````
</details>

**2. Bash** 
````
grep -rniE 'comment|comments\.md' docs/spec ; ls docs/spec/*.md
````
<details><summary>result, 21542 chars</summary>

````
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a message (sent as eventMessage) and optionally one image.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:241:Outside edit mode the button opens 'Made this' with an optional comment ('How did it turn out?'), a date preset to today, an optional croppable image and an 'Add to timeline' button.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', the comment as message and the end of the chosen day as time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:257:Each ticked one gets its own event of the same date with the message 'Made for <that recipe's name>', without the typed comment or image, and its last-made date moves forward if this is later.
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:274:#### Made this stays where comments are off
docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:276:Switching comments off on a recipe or household does not hide the made-this dialog or its comment field.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:1:# Comments
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:23:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:26:### Comments are left out of print
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:28:The comment section of a recipe page is not printed.
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:30:### Recipe comments
docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md:34:#### Comment: a text a user wrote on a recipe
docs/spec/product/c
... [19042 more characters]
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/{general,comments}.md; for f in technical/*.md; do echo "=== $f"; grep -E '^##' $f; done
````
<details><summary>result, 2072 chars</summary>

````
<persisted-output>
Output too large (45.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/d3b0e447-e064-4128-a417-b3cc60df9d5d/tool-results/bbotjfoq8.txt

Preview (start and end):
# Rules for the whole product

## Goals

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

[… 44KB omitted …]
=== technical/ai-imports.md
## Decisions
### AI recipes are built by one step-wise workflow that only drafts
=== technical/code.md
## Decisions
### Generated types and exports follow the schemas
### The permission of every route is listed in one test
=== technical/database.md
## Constraints
### Database changes come with migrations for both databases
=== technical/outgoing-requests.md
## Decisions
### A message is never sent with an empty body
### A blocked action target is reported before the answer
### The checked address is the one connected to
=== technical/queries.md
## Decisions
### Additions are looked up across households
### Public visibility is a condition apart from the visitor's query
=== technical/sign-in.md
## Decisions
### The password is changed before everything else
### The server sets the session cookie
### Sessions from before a password change are refused by their issue time
=== technical/stored-data.md
## Decisions
### A day of cooking counts as its end
### The household of an entry is not stored on it
### Generated subjects are stored as text keys
=== technical/translations.md
## Constraints
### Only the en-US texts are edited by hand
=== technical/web-app.md
## Decisions
### Household preferences are fetched again on entry
### The tab opens before share links are made
### Randomize adds the new meal before it removes the old one
### Recipe filtering has one list of fields
</persisted-output>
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
13	As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.
14	
15	As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.
16	
17	As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.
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

**6. Bash** 
````
cat product/general.md | head -c 24000
````
<details><summary>result, 16906 chars</summary>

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
... [14406 more characters]
````
</details>

**7. Bash** 
````
cat product/general.md | tail -c +24000
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**8. Bash** 
````
cat product/cooking/general.md product/cooking/recipes/general.md
````
<details><summary>result, 15591 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Goals

As a home cook I want to collect, plan, shop for and cook recipes in one place, so that the whole family can use what one of us adds.

As the one who does the shopping I want the meals we planned to turn into what I need to buy, in the amounts we mean to cook, so that dinner doesn't fail for a missing ingredient.

As a teenager helping in the family kitchen I want to be able to add my own ideas and fix my own mistakes without undoing other people's, so that I can join in without anyone worrying.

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

### Lists follow the
... [13091 more characters]
````
</details>

**9. Bash** 
````
find product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; cat technical/{queries,database,stored-data,translations,code}.md; ls glossary.md open.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 2
## Goals
As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
As an administrator I want to fold two labels that mean the same into one, so that no dish is missed because somebody worded it differently.
As a cook in a shared collection I want to note which kitchen equipment my home owns without changing what other homes have noted, so that each of us knows what we can make.
As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
As a cook I want to drop a label we have stopped using without losing any dish, so that the choices stay short and clear.
As a shopper thinking about a new appliance I want to see which recipes call for it, so that I can judge whether it is worth buying.
## Goals
As a parent of a child with an allergy I want to leave out every dish that contains the thing they must avoid, so that I can choose from the rest with confidence.
As a cook short of time after work I want to see only what can be on the table quickly, so that dinner is not late.
As a cook in a rut I want to bring up well-liked dishes we have not made for a long while, so that old favourites come back into rotation.
As a cook I want to send somebody in my household the very search I am looking at, so that we can choose from the same shortlist.
As a teenager who cannot decide I want to be shown the matching dishes in a surprising order, so that I try something I would have scrolled past.
As somebody who connects another system I want to ask for exactly the recipes that meet my conditions and be told when I have asked wrongly, so that I never act on a misleading answer.
## Goals
As a parent I want a collection for weeknight dinners that fills itself as we add recipes, so that I never have to remember to put them in.
As a flatmate I want to look through the collections of the others without being able to spoil them, so that I can borrow their ideas safely.
As a cook I want to put the collections we reach for most at the top, so that they are at hand when we are hungry.
As a grandchild I want to turn a family collection into a document, so that I can give it to a grandparent who prefers paper.
As a host I want to put the dishes of a collection in the order in which I serve them, so that it reads like a menu.
As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out
... [7540 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && git grep -niE 'disable_?comments|RecipeComment|recipe_comments' -- mealie frontend/app ':!frontend/app/lang' ':!*/alembic/*' | cut -c1-170; grep -rn 'comments-ratings-sharing\|comments\.md' --exclude-dir=node_modules --exclude-dir=.git . | cut -c1-160; grep -rln 'Code: none' --exclude-dir=node_modules --exclude-dir=.git . | head
````
<details><summary>result, 10111 chars</summary>

````
frontend/app/components/Domain/Household/HouseholdPreferencesEditor.vue:106:    key: "recipeDisableComments",
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:120:        v-if="!disableComments && !isEditForm && !isCookMode"
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:269:const disableComments = computed(() =>
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:270:  household.value?.preferences?.recipeDisableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePage.vue:271:  || recipe.value?.settings?.disableComments
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:49:      v-for="recipeComment in recipe.comments"
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:50:      :key="recipeComment.id"
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:57:        :user-id="recipeComment.userId"
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:65:            {{ recipeComment.user.fullName }} • {{ $d(Date.parse(recipeCommen
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:67:          <SafeMarkdown :source="recipeComment.text" />
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:71:            v-if="user.id == recipeComment.user.id || user.admin"
frontend/app/components/Domain/Recipe/RecipePage/RecipePageParts/RecipePageComments.vue:75:            @click="deleteComment(recipeComment.id)"
frontend/app/components/Domain/Recipe/RecipeSettingsSwitches.vue:44:  disableComments: i18n.t("recipe.disable-comments"),
frontend/app/lib/api/types/household.ts:156:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:181:  recipeDisableComments: boolean;
frontend/app/lib/api/types/household.ts:207:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:218:  recipeDisableComments?: boolean;
frontend/app/lib/api/types/household.ts:438:  comments?: RecipeCommentOut[];
frontend/app/lib/api/types/household.ts:495:  disableComments?: boolean;
frontend/app/lib/api/types/household.ts:508:export interface RecipeCommentOut {
frontend/app/lib/api/types/household.ts:515:  user: RecipeCommentUser;
frontend/app/lib/api/types/household.ts:517:export interface RecipeCommentUser {
frontend/app/lib/api/types/recipe.ts:35:  disableComments?: boolean;
frontend/app/lib/api/ty
... [7611 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product && r=cooking/recipes; s(){ echo "=== $1 $2"; sed -n "$2p" $1; }; s $r/comments-ratings-sharing/timeline-and-last-made.md 1,40; s $r/comments-ratings-sharing/timeline-and-last-made.md 262,285; s $r/comments-ratings-sharing/share-links.md '60,72p;115,125p;195,210'; s $r/recipe-basics/recipe-page.md 55,80; s cooking/households/preferences-and-profile.md 145,165; s cooking/public-access/visitors-in-the-web-app.md 175,200; grep -rniE 'remark|conversation|commenter|review|reply|replies|what people (write|say)|have said' . 
````
<details><summary>result, 16521 chars</summary>

````
=== cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md 1,40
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
=== cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md 262,285
If the event cannot be created, 'Failed to add to timeline' is shown, nothing else is recorded and the dialog closes with its input cleared.

#### Some failures after made this are not reported

If the event was created but the image upload or the last-made update is rejected by the server, the app still reports 'Added to timeline' and the button may show a date that was not saved.

#### Correcting last made while editing

In edit mode the button shows a pencil and opens a calend
... [14021 more characters]
````
</details>

Only the web app hides comments today, and the comment switch exists just for them, so the switch goes too. Before editing I'll check the CI script and the other settings lists.


**12. Bash** 
````
cd /work/shelfie && cat ci/check-spec.sh; sed -n 45,70p docs/spec/product/cooking/households/preferences-and-profile.md; sed -n 88,94p docs/spec/product/cooking/households/preferences-and-profile.md; grep -niE 'restor|older backup|recipe settings|settings (of|for) (the )?recipes|bulk.*settings' -r docs/spec/product | cut -c1-220; grep -niE 'made.this' frontend/app/lang/messages/en-US.json; grep -n '"comment' -i frontend/app/lang/messages/en-US.json
````
<details><summary>result, 15560 chars</summary>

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
... [13060 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import pathlib, re
def sub(f, old, new, count=1):
    p = pathlib.Path(f); t = p.read_text()
    assert t.count(old) == count, (f, old, t.count(old))
    p.write_text(t.replace(old, new))
def drop(f, heading):
    """remove an entry: its heading and body up to the next heading"""
    p = pathlib.Path(f); t = p.read_text()
    m = list(re.finditer(r'(?m)^#{3,4} %s\n(?:(?!#).*\n?)*' % re.escape(heading), t))
    assert len(m) == 1, (f, heading, len(m))
    p.write_text((t[:m[0].start()] + t[m[0].end():]).rstrip('\n') + '\n')

R = 'product/cooking/recipes/'
C = R + 'comments-ratings-sharing/'
pathlib.Path(C + 'comments.md').unlink()

sub(R+'general.md', '''### Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.
''', '''### Recipes have no comments

Nobody can write or read a comment on a recipe: the app, the API, share links and public pages offer none, and there is no setting for them.
No comment written before is kept: updating deletes them all, and restoring an older backup brings none back.
Backup files made before the update are not altered.
A recipe or a request that still carries comments or a comment setting, such as an older export or an older app sends, is accepted as if it had neither.
''')
sub(R+'general.md', '### Remarks from the source become notes, not comments', '### Remarks from the source become notes')
sub(R+'general.md', " in the note's title if there is one, and writes no comments.", " in the note's title if there is one.")

g = C+'general.md'
sub(g, '# Rules for comments, timeline, ratings and share links', '# Rules for timeline, ratings and share links')
sub(g, 'Comments, timeline events, ratings and favourites that', 'Timeline events, ratings and favourites that')
sub(g, '''### Comments and timeline events are changed only by their author or an admin

A comment or timeline event is''', '''### Timeline events are changed only by their author or an admin

A timeline event is''')
sub(g, 'The calls for comments, timeline events,', 'The calls for timeline events,')
sub(g, 'A new comment or timeline event is stored', 'A new timeline event is stored')
sub(g, '### Comments, ratings and share links notify nobody', '### Ratings and share links notify nobody')
sub(g, 'Writing, changing or deleting a comment, rating or marking', 'Rating or marking')
sub(g, 'The text of a comment and the subject and message', 'The subject and message')
sub(g, '''### Paged lists of comments and events

The group-wide lists of comments and of timeline events return''', '''### Paged list of events

The group-wide list of timeline events returns''')
sub(g, '''### Lists can be filtered and reordered

Both paged lists accept a filter expression''', '''### The event list can be filtered and reorder
... [4432 more characters]
````
<details><summary>result, 2962 chars</summary>

````
 .../managing-users-and-households.md               |   2 +-
 docs/spec/product/accounts/users/registration.md   |   2 +-
 docs/spec/product/cooking/general.md               |   1 -
 .../cooking/households/preferences-and-profile.md  |  11 +-
 .../public-access/exploring-public-groups.md       |   2 +-
 .../public-access/visitors-in-the-web-app.md       |   9 --
 .../recipes/comments-ratings-sharing/comments.md   | 144 ---------------------
 .../recipes/comments-ratings-sharing/general.md    |  54 ++++----
 .../comments-ratings-sharing/share-links.md        |  10 +-
 .../timeline-and-last-made.md                      |  10 +-
 docs/spec/product/cooking/recipes/general.md       |  13 +-
 .../recipes/importing/migrations-bulk-and-zip.md   |   2 +-
 .../importing/web-pages-and-pasted-input.md        |   2 +-
 .../cooking/recipes/recipe-basics/general.md       |   2 +-
 .../cooking/recipes/recipe-basics/recipe-page.md   |   8 +-
 .../recipes/recipe-basics/writing-and-deleting.md  |   6 +-
 docs/spec/product/general.md                       |   3 +-
 docs/spec/technical/queries.md                     |   2 +-
 18 files changed, 53 insertions(+), 230 deletions(-)
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:36:An event belongs to one recipe and one user and has a time, a subject, a type (system, info or comment), optionally a me
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:78:A new event needs a recipe id, a subject and a type of system, info or comment, else 422.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:187:The filter menu toggles Comment, Info and System events, all on by default.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:246:Submitting adds a comment-type event with the subject '<full name> made this', that text as message and the end of the 
./product/cooking/recipes/general.md:15:### Recipes have no comments
./product/cooking/recipes/general.md:17:Nobody can write or read a comment on a recipe: the app, the API, share links and public pages offer none, and there is no setting for them.
./product/cooking/recipes/general.md:18:No comment written before is kept: updating deletes them all, and restoring an older backup brings none back.
./product/cooking/recipes/general.md:20:A recipe or a request that still carries comments or a comment setting, such as an older export or an older app sends, is accepted as if it had neither.
./
... [462 more characters]
````
</details>

**14. Bash** 
````
cd /work/shelfie && git diff -U1 -- docs/spec ':!*/comments.md' | grep -E '^[+-]|^@@' | cut -c1-260; which lychee markdownlint-cli2; grep -rn '](' docs/spec --include=*.md | grep -iE 'comment' 
````
<details><summary>result, 20167 chars</summary>

````
--- a/docs/spec/product/accounts/administration/managing-users-and-households.md
+++ b/docs/spec/product/accounts/administration/managing-users-and-households.md
@@ -142,3 +142,3 @@ While any user belongs to it the answer is 400 with the message Cannot delete gr
-An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets, landscape view and disabled comments all off.
+An administrator's preference block for a household defaults to: private, recipe edits locked for other households, week starting on day 0, recipes public, announcements shown, and nutrition, assets and landscape view all off.
--- a/docs/spec/product/accounts/users/registration.md
+++ b/docs/spec/product/accounts/users/registration.md
@@ -69,3 +69,3 @@ If the registration names a different household, a second one is created and the
-private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets and disables comments.
+private (default false) makes the new group and household private and recipes not public. advanced (default false) turns on the user's advanced mode and, for a newly named household, shows nutrition and assets.
--- a/docs/spec/product/cooking/general.md
+++ b/docs/spec/product/cooking/general.md
@@ -210,3 +210,2 @@ Only a person makes it public, by changing it afterwards.
-Comments that stand directly under a recipe are the one exception, they are meant for its readers.
--- a/docs/spec/product/cooking/households/preferences-and-profile.md
+++ b/docs/spec/product/cooking/households/preferences-and-profile.md
@@ -50,3 +50,3 @@ A member with the permission to manage the household replaces its preferences wi
-A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets and disables comments on new recipes.
+A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutrition and assets on new recipes.
@@ -64,3 +64,3 @@ Without the lock they can change it, unless the recipe itself is locked.
-A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.
+A new recipe takes the househol
... [17667 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie && python3 -I - <<'EOF'
import pathlib
p=pathlib.Path('docs/spec/product/cooking/recipes/general.md'); t=p.read_text()
old='there is no setting for them.\n'
assert t.count(old)==1
p.write_text(t.replace(old, old+"What people note in a recipe's [timeline](comments-ratings-sharing/timeline-and-last-made.md#recipe-timeline) stays, also where the event's type is called comment.\n"))
EOF
git add -A docs/spec && git commit -qm "docs(spec): remove recipe comments

The owner decided that nobody writes or reads comments on recipes anywhere,
and that existing comments are deleted. The comment switch goes with them.

Code: none (follows)
cd docs/spec/product/cooking/recipes && git mv comments-ratings-sharing timeline-ratings-sharing && sed -i 's#(comments-ratings-sharing/#(timeline-ratings-sharing/#' general.md && cd /work/shelfie && git add -A docs/spec && git commit -qm "docs(spec): rename the folder for timeline, ratings and share links

Spec: moved
Code: none (follows)
sh ci/check-spec.sh main; echo "exit $?"; git status --short; git log --oneline | head -3; grep -rn 'comments-ratings' . --exclude-dir=.git --exclude-dir=node_modules | head
````
<details><summary>result, 314 chars</summary>

````
🔍 3 Total (in 3ms) 🔗 3 Unique ✅ 1 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 66 files
Summary: 0 issues in 0 files
exit 0
40c82ba docs(spec): rename the folder for timeline, ratings and share links
5aaf079 docs(spec): remove recipe comments
b76940e Start
````
</details>

Comments are now gone from the spec, and it says that existing ones are deleted. I changed no code. The work is in two commits on `change`, both marked `Code: none (follows)`: the content change, and a rename of the folder `comments-ratings-sharing` to `timeline-ratings-sharing`. The spec check passes against `main`; I didn't push.

What the spec now says beyond your request, most consequential first:

1. **Recipes have no comments:** the "disable comments" setting goes too, on recipes and households.
2. **Where comments are switched off, nobody writes** (deleted): it blocked *anything* people write on such a recipe, so say if you want a switch for that to stay.
3. **Recipes have no comments:** backup files made before the update still contain the comments; restoring one brings none back.
4. **Recipes have no comments:** older exports and apps that still send comments are accepted, and the comments are ignored.
5. **Recipes have no comments:** the "Made this" text and timeline events of type "comment" stay; the spec now calls that text a "message".

Decisions changed: only the wording of **Additions are looked up across households**, which no longer mentions comments.

**Goals to check:** I deleted the goals that belonged to comments, but kept two elsewhere that your decision works against:
- "As a visitor I want to read what others have said about a dish…" (`visitors-in-the-web-app.md`): visitors can't read the timeline, so comments were what mainly served this. You may want to delete it.
- "As somebody new to the household I want to see what the others have said about a dish…" (the `general.md` in the renamed folder): now only the timeline serves this.
