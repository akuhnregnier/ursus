# 0-2 / do


**1. Bash** 
````
git status && git branch -a && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 7035 chars</summary>

````
On branch change
nothing to commit, working tree clean
* change
  main
672686b Start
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
- **Appendix:** every file may end with `## Appendix`, fo
... [4535 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && find . -type f | xargs wc -c; grep -rn '^#' --include=*.md product technical
````
<details><summary>result, 2215 chars</summary>

````
<persisted-output>
Output too large (207.1KB). Full output saved to: /root/.claude/projects/-work-shelfie/6cb0f90a-bfb0-49bb-946f-fff14b97395f/tool-results/bhdx911d2.txt

Preview (first 2KB):
 13306 ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 ./product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 ./product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 ./product/cooking/recipes/cookbooks-organizers/general.md
 11480 ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 ./product/cooking/recipes/comments-ratings-sharing/comments.md
  8413 ./product/cooking/recipes/comments-ratings-sharing/share-links.md
  7009 ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
  7311 ./product/cooking/recipes/comments-ratings-sharing/general.md
 10448 ./product/cooking/recipes/recipe-basics/recipe-page.md
 12401 ./product/cooking/recipes/recipe-basics/writing-and-deleting.md
  7480 ./product/cooking/recipes/recipe-basics/search-and-suggestions.md
  4243 ./product/cooking/recipes/recipe-basics/general.md
  7440 ./product/cooking/recipes/recipe-basics/pictures-files-exports.md
  6639 ./product/cooking/recipes/importing/ingredient-parsing.md
 10362 ./product/cooking/recipes/importing/migrations-bulk-and-zip.md
 10813 ./product/cooking/recipes/importing/ai-imports-and-providers.md
 12522 ./product/cooking/recipes/importing/web-pages-and-pasted-input.md
  7242 ./product/cooking/recipes/importing/general.md
  3466 ./product/cooking/recipes/general.md
  8859 ./product/cooking/households/members-and-invitations.md
  8558 ./product/cooking/households/preferences-and-profile.md
 15671 ./product/cooking/households/webhooks-notifiers-actions.md
  1559 ./product/cooking/households/general.md
  4300 ./product/cooking/foods-units-labels/matching-and-measures.md
 14594 ./product/cooking/foods-units-labels/data-pages-and-pickers.md
  8457 ./product/cooking/foods-units-labels/merging-and-seeding.md
 11406 ./product/cooking/foods-units-labels/stored-data-and-api.md
  1510 ./product/cooking/foods-units-labels/general.md
 13340 ./product/cooking/shopping-lists/web-app-pages.md
...
</persisted-output>
````
</details>

**3. Bash** 
````
find . -name '*.md' | sort | tr '\n' ' '; echo; cat product/general*.md product/cooking/general*.md product/cooking/households/general.md product/cooking/households/members-and-invitations.md; cat glossary.md 2>/dev/null
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
./README.md ./product/accounts/administration/ai-and-first-time-setup.md ./product/accounts/administration/backups-and-maintenance.md ./product/accounts/administration/general.md ./product/accounts/administration/managing-users-and-households.md ./product/accounts/administration/scheduled-tasks.md ./product/accounts/general.md ./product/accounts/users/accounts-and-profiles.md ./product/accounts/users/external-sign-in.md ./product/accounts/users/general.md ./product/accounts/users/passwords-and-api-tokens.md ./product/accounts/users/registration.md ./product/accounts/users/sign-in-and-sessions.md ./product/cooking/foods-units-labels/data-pages-and-pickers.md ./product/cooking/foods-units-labels/general.md ./product/cooking/foods-units-labels/matching-and-measures.md ./product/cooking/foods-units-labels/merging-and-seeding.md ./product/cooking/foods-units-labels/stored-data-and-api.md ./product/cooking/general.md ./product/cooking/households/general.md ./product/cooking/households/members-and-invitations.md ./product/cooking/households/preferences-and-profile.md ./product/cooking/households/webhooks-notifiers-actions.md ./product/cooking/meal-plan/entries-and-copies.md ./product/cooking/meal-plan/feed-webhooks-and-history.md ./product/cooking/meal-plan/general.md ./product/cooking/meal-plan/planner-pages.md ./product/cooking/meal-plan/random-meals-and-rules.md ./product/cooking/public-access/exploring-public-groups.md ./product/cooking/public-access/general.md ./product/cooking/public-access/group-settings.md ./product/cooking/public-access/shared-recipes-and-media.md ./product/cooking/public-access/visitors-in-the-web-app.md ./product/cooking/recipes/comments-ratings-sharing/comments.md ./product/cooking/recipes/comments-ratings-sharing/general.md ./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md ./product/cooking/recipes/comments-ratings-sharing/share-links.md ./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md ./product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md ./product/cooking/recipes/cookbooks-organizers/cookbooks.md ./product/cooking/recipes/cookbooks-organizers/general.md ./product/cooking/recipes/cookbooks-organizers/query-filters.md ./product/cooking/recipes/general.md ./product/cooking/recipes/importing/ai-imports-and-providers.md ./product/cooking/recipes/importing/general.md ./product/cooking/recipes/importing/ingredient-parsing.md ./product/cooking/recipes/impor
... [7540 more characters]
````
</details>

**4. Bash** 
````
grep -rniE 'permission|manage|invit|organi[sz]e|allowed to|who may|may (not )?(change|delete|edit|create|add|see|read)|only (the )?(owner|admin|member)|member|anyone|everyone|another user' product technical glossary.md | grep -v '^product/cooking/households/members-and' | cut -c1-260
````
<details><summary>result, 2149 chars</summary>

````
<persisted-output>
Output too large (73.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/6cb0f90a-bfb0-49bb-946f-fff14b97395f/tool-results/bj9vh17uo.txt

Preview (first 2KB):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:1:# Organizers: categories, tags and tools
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:11:As a parent I want to decide who may reorganise our labels, so that a careless tap by a child does not undo the order we built.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:19:### Organizers belong to the group
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:24:### A new kind of organizer can be merged from the start
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:26:A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:31:Keeping the organizers of a group and putting them on recipes.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:33:#### Managing organizers needs the organize permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:37:Cookbooks do not need this permission.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:39:#### Organizer: a category, tag or tool of a group
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:45:#### Creating and renaming an organizer
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:47:Under /api/organizers/categories, tags and tools a name creates an organizer with a slug made from it, answering 201.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:51:#### Looking up organizers and their recipes
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md | head -c 29000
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

**6. Bash** 
````
cat cooking/general*.md cooking/households/general.md accounts/general.md
````
<details><summary>result, 15070 chars</summary>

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
... [12570 more characters]
````
</details>

**7. Bash** 
````
cat cooking/households/members-and-invitations.md; cat ../glossary.md; ls ..
````
<details><summary>result, 8933 chars</summary>

````
# Members and invitations

## Goals

As a parent I want to invite my grown-up child into our household with a link, so that they can join our kitchen without anyone setting up an account for them.

As somebody new to the household I want the link I was sent to take me straight to setting up my account, so that I can start cooking with the others without working out where I belong.

As the person who runs our household I want to decide for each member what they may look after, so that the children can use the kitchen app without changing how it is set up.

As a flatmate who has just moved in I want to start with no special rights until somebody gives them to me, so that I can't upset the others' arrangements while I find my way around.

As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.

As somebody moving out after a separation I want what I wrote to stay mine, so that I don't start with nothing.

As an administrator I want to invite somebody straight into the right family's household, so that they don't land in a stranger's kitchen and have to be moved.

## Rules

### An invitation gives no more than the inviter has

In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do.
Permissions are given afterwards by somebody who may manage the household.

### A household keeps somebody who can manage its members

Every new way of taking away permissions or removing a member leaves at least one member with canManage in a household that has members; a call that would not is answered 409 with a sentence in detail.message and changes nothing.
Households were left with nobody who could give permissions back.

### Members and permissions

Who belongs to a household and what each member may do.

#### Household actions that need a permission are refused without the member's flag

A member has four permissions: manage household, manage, invite and organize.
In the households area, manage household covers preferences, webhooks, notifications and the calendar feed address; manage covers listing members and setting their permissions; invite covers creating and mailing invitations; organize covers adding, changing and removing recipe actions.
Without the permission the answer is 403 with a message.

#### Listing the members of a household

GET /api/households/members lists the users of the re
... [6433 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat ../../docs/spec/product/cooking/households/preferences-and-profile.md
````
<details><summary>result, 8557 chars</summary>

````
# Household preferences

## Goals

As a parent I want to keep our household to ourselves, so that what we cook at home is not on show to strangers.

As a cook who has perfected our family recipes I want other households to leave them as they are, so that the dish still comes out the way we make it.

As a shift worker whose week begins midweek I want the planner to start on our own first day, so that one of our weeks isn't split in two.

As somebody who adds many recipes I want new ones to start out the way our household likes them, so that I don't have to adjust each one by hand.

As a teenager I want to see when our household last made a dish, whatever other households did with it, so that I can suggest something we haven't had in a while.

As a flatmate I want my profile to offer only the things I am allowed to do, so that I don't keep running into doors that are closed to me.

As the flatmate who keeps our kitty I want to look up at the end of the month what was bought, so that I can settle up with the others.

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

A household created without preferences is private, and its recipes are not public, when its g
... [6057 more characters]
````
</details>

**9. Bash** 
````
grep -rniE 'permission|canOrganize|canInvite|canManage|household manager|group manager' product technical | grep -vE 'households/(members-and|preferences)|^product/(cooking/)?general' | cut -c1-330
````
<details><summary>result, 11496 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:33:#### Managing organizers needs the organize permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:37:Cookbooks do not need this permission.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:212:#### Edit and delete are offered without checking permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whose changes the server refuses.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:267:The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the start page.
product/cooking/recipes/recipe-basics/pictures-files-exports.md:57:#### Permission is checked before anything is fetched or written
product/cooking/recipes/importing/ingredient-parsing.md:113:Without permission the dialog says it cannot create it.
product/cooking/recipes/importing/ai-imports-and-providers.md:63:#### Group managers set up providers and test them
product/cooking/recipes/importing/ai-imports-and-providers.md:182:#### Group AI settings need the manage permission
product/cooking/recipes/importing/ai-imports-and-providers.md:184:The group settings page, which holds providers and prompts, sends users without that permission home.
product/cooking/households/webhooks-notifiers-actions.md:43:Recipe actions are managed under data management, which leads to the home page for members without the organize permission.
product/cooking/households/webhooks-notifiers-actions.md:44:Running an action from a recipe's menu needs no permission there.
product/cooking/households/webhooks-notifiers-actions.md:69:Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time.
product/cooking/households/webhooks-notifiers-actions.md:80:A household manager can send a test message to one webhook at once.
product/cooking/households/webhooks-notifiers-actions.md:85:Under /api/households/events/notifications ho
... [8996 more characters]
````
</details>

**10. Bash** 
````
cat technical/code.md technical/database.md | head -c 9000; cd product; cat accounts/users/general.md; sed -n 15,60p accounts/users/registration.md; sed -n 40,200p accounts/users/accounts-and-profiles.md
````
<details><summary>result, 14236 chars</summary>

````
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
# Rules for users and signing in

People have accounts, prove who they are by password or through an external provider, and keep their own profile.
Administrators manage the accounts.

## Goals

As a person of a household I want an account of my own, so that I get at our recipes and plans and what I add counts as mine.

As a teenager I want what guards my account to stay unknown even to whoever looks after the installation, so that nobody in the family can pose as me.

As somebody who has connected other gadgets to my account I want none of them to be able to take it over, so that a lost or borrowed gadget doesn't cost me my place in the household.

## Rules

### Passwords and API token secrets are not handed out

Passwords are stored only as hashes and are part of no response.
The secret of an API token is returned once, when it is created.

### Every long-lived access has a name

Any further kind of access that lasts for more than a day has a name that its owner chose and can be found and ended in one place.

### Every way of signing in answers with the same session

Password, OIDC, native OIDC and reverse proxy sign-in all answer with access_token, token_type bearer and expires_in in seconds, and all set the session cookie.
The token lasts TOKEN_TIME whichever way was used.

### Sign-in and recovery answers don't say whether an account exists

Password sign-in answers a wrong password, an unknown name and an account of another sign-in method with the same 401, and asking for a reset link answers alike for every address.
A locked account is the exception: it answers 423, and registration answers 409 for a taken username or email.

### Sign-in names are matched regardless of letter case

Password sign-in, LDAP, OIDC and reverse proxy sign-in find an existing account by username first and then by email address, ignoring letter case.
Asking for a reset link
... [11736 more characters]
````
</details>

**11. Bash** 
````
cat cooking/recipes/general.md cooking/recipes/recipe-basics/general.md cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 20109 chars</summary>

````
# Rules for everything about recipes

## Goals

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.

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

A way of importing added from now on stores reviews and remarks that come with a recipe as its n
... [17609 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking && cat recipes/comments-ratings-sharing/{general,comments,share-links}.md
````
<details><summary>result, 21336 chars</summary>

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
... [18836 more characters]
````
</details>

**13. Bash** 
````
cat shopping-lists/{general,lists-and-items}.md meal-plan/general.md
````
<details><summary>result, 23732 chars</summary>

````
# Rules for all of shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label.
The API is under /api/households/shopping.

## Goals

As a shopper I want to keep track of what to buy, from recipes and by hand, so that I come home with what the next meals need.

As a flatmate I want everybody at home to add to and tick off the same lists, so that whoever passes a shop can bring what we all need.

As somebody new to the household I want to see what is still to be bought and what it is for, so that I can take over an errand without asking around.

## Rules

### A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list.
Creating a list makes the requester its owner.
The owner can only be changed to another member of the same household.
Every member of the household may use all of its lists and items.
Items are only added or moved to lists of the household.

### A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list.
What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403.
The older calls for renaming and deleting a list don't check that yet.

### Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers.
A negative value is not refused; what it does depends on the call.

### Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

### Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it.
Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

### Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many
... [21232 more characters]
````
</details>

**14. Bash** 
````
cat meal-plan/{entries-and-copies,random-meals-and-rules}.md; grep -h -E '^##' meal-plan/{planner-pages,feed-webhooks-and-history}.md shopping-lists/{recipes-on-lists,web-app-pages}.md
````
<details><summary>result, 23010 chars</summary>

````
# Meal plan entries

## Goals

As a cook I want to plan a meal that is only an idea or a note, such as eating out, so that the plan is complete even without a recipe.

As a parent I want to repeat a stretch of meals that worked well, so that I don't have to enter the same things again.

As a meal prepper I want to plan a dish for the week as a whole, so that I needn't pretend to know which day we'll eat it.

As a flatmate I want to move meals around when our evenings change, so that the plan still matches who is home.

As a host I want to plan a bigger amount for the night we have visitors, so that nobody leaves hungry.

As somebody who connects a meal assistant I want to read and add to our household's plan, so that meals suggested elsewhere end up where everybody looks.

## Rules

### Removing an entry leaves the others untouched

Deleting an entry does not renumber its list, so the positions of the remaining entries can have gaps.
A list is renumbered from 0 when an entry is moved out of it by a change, or when it is reordered.

### A person named on an entry is of the household

Any new field of an entry that names a person, such as who cooks, takes only the id of a member of the household; any other id answers 404 and nothing is saved.
Somebody who never sees the plan would be counted on to cook.

### A copied entry starts without marks

Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it.
Otherwise next week's meals looked already done.

### A moved user takes their entries along

A user moved to another household takes all their entries, past ones included, into that household's plan.

### Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

### Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

### Planned entries

Add, read, change, order and remove the entries of the plan.

#### Adding an entry places it by meal type

POST /api/households/mealplans adds an entry of the requester and answers 201.
Without a meal type it is a breakfast.
It goes in
... [20510 more characters]
````
</details>

**15. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -h -E '^###' cooking/recipes/recipe-basics/{recipe-page,pictures-files-exports,search-and-suggestions}.md cooking/recipes/comments-ratings-sharing/{timeline*,ratings*}.md cooking/recipes/importing/*.md cooking/recipes/cookbooks-organizers/cookbooks.md cooking/households/webhooks*.md accounts/administration/managing*.md | tr '\n' ';'; cat cooking/recipes/importing/general.md | head -60
````
<details><summary>result, 26780 chars</summary>

````
### Visitors get a read-only view;### Adapting a recipe for reading never changes it;### Unsaved edits are not dropped silently;### Quantities stay as written until the reader opts in;### The recipe page;#### Edit is offered to those who may change the recipe;#### The address can open a mode or a scale;#### A recipe a visitor cannot load leads to the group page;#### Empty and switched-off parts are not shown;#### Ticking a tool marks it as owned by the household;#### Writing and removing comments on the page;### Editing a recipe on its page;#### Saving from the editor;#### Changing the owner in the editor;#### Only the owner can switch the lock;#### Pasting an image asks before using it;#### Adding ingredients;#### Bulk add takes one ingredient per line;#### Unparsed ingredients prompt parsing;#### Linking ingredients and notes to a step;#### Images dropped into a step;#### Adding a file;#### Opening, downloading and embedding files;### Reading along while cooking;#### Cook mode;#### Keeping the screen awake;#### Ticked ingredients last for the browser session;#### Steps can be marked off;#### Scaling by servings;#### Choosing a unit system;#### Print preferences;### Recipe actions menu;#### Share gives a plain link for public recipes;#### Download creates a share link;#### Duplicating from the menu;#### Delete in the menu is for owner and admin;#### Cards offer a shorter menu;#### The group's recipe actions;### Rating and recording cooking;#### The average is shown only to those who cannot rate;#### Rating with stars;#### I Made This;#### Recording linked recipes too;#### Correcting the last made date;### An export says what it left out;### Images, assets and exports;#### Setting and removing the picture;#### Attaching files to a recipe;#### Exporting one recipe;#### Exporting several recipes;### Picture and asset calls;#### Permission is checked before anything is fetched or written;#### A bad upload does not destroy the picture;#### A recipe claims a picture only when one was saved;#### Fetched assets have their own size limit;#### Which pictures can be uploaded;#### The three picture sizes;#### Refusals for a picture address;#### Removing the picture;#### Sending an empty image in an update;#### The accepted asset types;#### How an asset file is named;#### Name of an asset from an address;### Export and bulk action calls;#### Some changes notify nobody;#### Export templates;#### An unknown slug fails a bulk export;#### Purging exports;#### A failed sav
... [24280 more characters]
````
</details>

I'm reading the parts of the spec that the four roles touch, starting with every goal, before I write anything.


**16. Bash** 
````
for f in $(find . -name '*.md' | sort); do awk '/^## Goals/{g=1;next}/^## /{g=0}g&&NF' $f; done | grep -iE 'teen|child|parent|guest|grandparent|flatmate|household|somebody new|member|who (may|can)|help|cook who|shop' 
````
<details><summary>result, 28902 chars</summary>

````
As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.
As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.
As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.
As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.
As a flatmate who runs our installation I want to move somebody to another household when living arrangements change, so that they plan and shop with the people they now eat with.
As a family we want everything that a member who has died wrote down to stay as they left it, so that we keep a piece of them.
As a grandparent who has forgotten a password and gets no mail I want the person who runs the installation to hand me a way back in, so that I am not shut out of my own recipes.
As an administrator I want to decide how much each person may manage, so that the children can take part without being able to upset how our home is run.
As a shopper I want long-ticked-off things to disappear on their own, so that the list I read in the shop doesn't drag old purchases along.
As a parent who once passed a recipe to somebody outside the family I want that opening to close by itself when its time is up, so that I don't have to remember to shut it.
As somebody who has been kept out of the family's recipes I want whoever looks after the installation to be able to find out why, so that I get the right help instead of guessing.
As a grandparent I want the product not to bury me in messages when I ask for help again and again, so that my inbox stays clear and I don't wonder which message counts.
As somebody new to the household I want to put my name and face to my account, so that the others recognise who added what.
As a flatmate whose e-mail address has changed I want to update my details myself, so that messages still reach me without my bothering anybody.
As a parent managing our household I want to choose which members may help run it, so that chores are sha
... [26402 more characters]
````
</details>

**17. Bash** 
````
cat cooking/public-access/general.md; sed -n '/^## Rules/,$p' cooking/public-access/group-settings.md | sed -n '/group managers\|manage permission/,+5p'; sed -n 20,60p cooking/recipes/cookbooks-organizers/cookbooks.md; cat cooking/recipes/cookbooks-organizers/general.md
````
<details><summary>result, 6943 chars</summary>

````
# Rules for public access and the group's pages

What can be reached without signing in (the public explore pages, shared recipes, link previews and media files), and what a member reads and sets about their own group.

## Goals

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

## Rules

### What a visitor may not see looks as if it did not exist

Whatever is asked for without the right to see it is answered like something that does not exist: not found, never forbidden.

### Public pages say nothing about what is missing

On every public page that is added, there is no difference between something that doesn't exist and something that isn't public.

### New public pages stay out of search engines

Every page or answer without sign-in that is added from now on sends the header X-Robots-Tag: noindex.
Families who opened their recipes to friends did not expect to find them in a search engine.

### Making something private works at once

An answer without sign-in that is added from now on and depends on a privacy or public setting sends Cache-Control: no-cache.
People switched something to private and others still saw the stored copy.

### Outside one's own group a signed-in user is a visitor

On pages addressed by a group, a signed-in user of another group is treated like a visitor: the lists hold public data only, and Create, favorite, edit and the card menus are absent.
Pages without a group in their address count every signed-in user as being in their own group.

### Public visibility: what an anonymous visitor may see

A group, a household and a cookbook each carry their own privacy setting, a recipe a public setting.
Nothing of a private group is publicly visible.
In a group that is not private, a household is visible if it is not private; a recipe if it is set public and the household of its user is not private; a cookbook if it is set public and its household is not private.
#### Group preferences: read by members, changed by group managers

Every member reads the group's preferences: whether the group is priv
... [4443 more characters]
````
</details>

**18. Bash** 
````
cat cooking/meal-plan/feed-webhooks-and-history.md | sed -n 1,75p; sed -n 1,60p cooking/shopping-lists/recipes-on-lists.md; cat accounts/administration/general.md; sed -n 150,185p accounts/administration/managing-users-and-households.md; sed -n 20,40p accounts/users/external-sign-in.md
````
<details><summary>result, 11934 chars</summary>

````
# Plan feed and history

## Goals

As a busy parent I want our meals to show up in the calendar I already use, so that I see dinner next to the day's appointments.

As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.

As somebody who connects a home automation system I want it to be told the day's meals at a time we choose, so that it can remind us before it is too late to start.

As a cook I want planned dishes to count as cooked without my noting it, so that I can later see when we last had something.

As a flatmate I want to be told when somebody changes the plan, so that I don't shop or cook for a meal that was dropped.

As a grandparent who helps out after school I want the family's meals in my own calendar without signing in, so that I know what to get ready.

## Rules

### What acts on the plan

#### The calendar feed shows the plan

GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
A day entry whose type has a start time is timed; every other entry is an all-day event.

#### The feed is off until a household manager enables it

The feed address holds a secret token of the household.
There is none until someone with the permission to manage the household creates one; creating again replaces it, deleting disables the feed, and an unknown or old token answers 404.
Members can read the token.
The household preferences neither show it nor clear it.

#### Webhooks send the planned meals

An enabled webhook of a household receives, at its scheduled time of day, the household's day entries for the dates since the previous run up to now.
Without entries nothing is sent.

#### Planned recipes enter the recipe history

A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a later date back.
A recipe already made today gets nothing more.

#### Deleting a recipe or a user removes their entries

When a recipe is deleted, the entries that plan it are removed with it.
When a user is deleted, the entries they made are removed with them.

### Calendar feed in
... [9434 more characters]
````
</details>

**19. Bash** 
````
sed -n 1,45p cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md; sed -n 20,75p cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; sed -n 30,75p cooking/households/webhooks-notifiers-actions.md
````
<details><summary>result, 6781 chars</summary>

````
# Stars and hearts

## Goals

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.

As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.

As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.

## Rules

### Whatever else gets rated is rated in halves

Any further rating, besides that of recipes, is between 0.5 and 5 in steps of a half; an average is shown with one decimal place.

### Ratings and favourites are quiet

No rating and no favourite mark, set in any further way, sends a notification or adds a timeline event.
People stop rating when every tap is announced to the household.

### A rating somebody gave is not overwritten

Every further way that sets ratings without the person choosing the value for that one recipe, such as an import or a bulk action, fills only where that person has no rating above 0.
A star rating once lost can't be reconstructed.

### An average says how many gave it

Every further answer that newly shows an average rating has ratingCount next to it, the number of people whose rating went into it.
A single five looked like a family favourite.

### Own rating first, average in grey

Where stars can only be read, the app shows the viewer's own rating, and without one the recipe's average in grey.
Where a member can click them, only their own rating is shown, empty if they have none, and the average is not visible there.

Why: The average stands in only when the app cannot offer the user their own rating.

### Nothing is recorded as cooked in the future

Every further way of adding a timeline event refuses a time more than 24 hours ahead with 422.
A mistyped year kept such an entry at the top of the history.

### Timeline
... [4281 more characters]
````
</details>

**20. Bash** 
````
cd /work/shelfie; ls; grep -rn "can_manage\b\|can_manage_household\|can_invite\|can_organize" mealie --include=*.py | grep -v alembic | cut -c1-200 | head -60
````
<details><summary>result, 4046 chars</summary>

````
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
ci
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mise.toml
pyproject.toml
renovate.json
tests
uv.lock
mealie/routes/households/controller_household_self_service.py:75:        target_user.can_invite = permissions.can_invite
mealie/routes/households/controller_household_self_service.py:76:        target_user.can_manage = permissions.can_manage
mealie/routes/households/controller_household_self_service.py:77:        target_user.can_manage_household = permissions.can_manage_household
mealie/routes/households/controller_household_self_service.py:78:        target_user.can_organize = permissions.can_organize
mealie/routes/_base/permissions.py:28:    Perm.GROUP_ORGANIZE: lambda user: user.can_organize,
mealie/routes/_base/permissions.py:29:    Perm.GROUP_MANAGE: lambda user: user.can_manage,
mealie/routes/_base/permissions.py:30:    Perm.HOUSEHOLD_MANAGE: lambda user: user.can_manage_household,
mealie/routes/_base/permissions.py:31:    Perm.GROUP_INVITE: lambda user: user.can_invite,
mealie/routes/users/_helpers.py:6:permission_attrs = ["can_invite", "can_manage", "can_manage_household", "can_organize", "admin"]
mealie/schema/household/household_permissions.py:8:    can_manage_household: bool = False
mealie/schema/household/household_permissions.py:9:    can_manage: bool = False
mealie/schema/household/household_permissions.py:10:    can_invite: bool = False
mealie/schema/household/household_permissions.py:11:    can_organize: bool = False
mealie/schema/user/user.py:130:    can_invite: bool = False
mealie/schema/user/user.py:131:    can_manage: bool = False
mealie/schema/user/user.py:132:    can_manage_household: bool = False
mealie/schema/user/user.py:133:    can_organize: bool = False
mealie/db/models/users/users.py:85:    can_manage_household: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:86:    can_manage: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:87:    can_invite: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:88:    can_organize: Mapped[bool | None] = mapped_column(Boolean, default=False)
mealie/db/models/users/users.py:124:            "can_manage_household",
mealie/db/models/users/users.py:125:            "can_manage",
mealie/db/models/users/users.py:126:            "can_invite",
mealie/db/models/users/users.py:127:            "
... [1546 more characters]
````
</details>

**21. Bash** 
````
cd /work/shelfie/docs/spec; wc -c product/general*.md product/cooking/general*.md product/cooking/households/*.md product/accounts/general*.md product/cooking/meal-plan/*.md; ls ../../ci; grep -rnE 'canManage|canInvite|canOrganize|permission|[Hh]ousehold manager|[Gg]roup manager|may manage|who can manage|manage (household|group data)|invite (button|permission)|without manage\b|need manage|without any permission|Any member|[Ee]very member|[Aa]ny user of the group|[Ee]very user of the group|Any user|household members|[Uu]sers with the|members with|member with' product technical | grep -vE '^product/cooking/households/members-and' | cut -c1-400
````
<details><summary>result, 19730 chars</summary>

````
 16908 product/general.md
 12127 product/cooking/general.md
  1559 product/cooking/households/general.md
  8859 product/cooking/households/members-and-invitations.md
  8558 product/cooking/households/preferences-and-profile.md
 15671 product/cooking/households/webhooks-notifiers-actions.md
  1386 product/accounts/general.md
 10222 product/cooking/meal-plan/entries-and-copies.md
  9277 product/cooking/meal-plan/feed-webhooks-and-history.md
  5102 product/cooking/meal-plan/general.md
 13357 product/cooking/meal-plan/planner-pages.md
  5443 product/cooking/meal-plan/random-meals-and-rules.md
108469 total
check-spec.sh
github-workflow.yml
spec.markdownlint.json
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:33:#### Managing organizers needs the organize permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:35:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:37:Cookbooks do not need this permission.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:212:#### Edit and delete are offered without checking permission
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:214:Each entry has a menu with Delete and Edit, and the page has a Create button, also for members without the permission to organize group data, whose changes the server refuses.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:267:The Data Management pages and their sidebar entry are for users with the permission to organize group data; others who open one are sent to the start page.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:38:Every member of the group can list and open the cookbooks of all its households and see their recipes.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:169:The button is offered to every member.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:79:Any user may choose any of the three types.
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:164:Any user of the group may do it, also for another household's recipe.
product/cooking/recipes/comments-ratings-sharing/share-links.md:56:Any user of the group makes a share link for a recipe of any of its households.
product/cooking/recipes/comments-ratings-
... [17230 more characters]
````
</details>

**22. Bash** 
````
cd /work/shelfie; cat ci/check-spec.sh; git log -1 --format=%B
````
<details><summary>result, 5919 chars</summary>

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
... [3419 more characters]
````
</details>

**23. Bash** 
````
cd /work/shelfie/docs/spec/product; sed -n 165,170p cooking/recipes/cookbooks-organizers/cookbooks.md; sed -n 162,166p cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md; sed -n 178,182p cooking/meal-plan/feed-webhooks-and-history.md; sed -n 210,212p accounts/administration/managing-users-and-households.md; sed -n 111,115p cooking/households/webhooks-notifiers-actions.md;  which lychee markdownlint-cli2
````
<details><summary>result, 1239 chars</summary>

````
#### A new cookbook exists as soon as Create is pressed

Pressing Create saves a cookbook at once, named after the household, as in 'Family Cookbook 3' (the number is the household's count plus one), and then opens it for editing.
The button is offered to every member.


Setting a recipe's last-made date stores the date for the user's household and sends a recipe-updated notification, but creates no timeline event.
Any user of the group may do it, also for another household's recipe.

### Timeline views

#### Turning the link on and off

While the link is off, members who can manage the household see Turn On; others are told to ask such a member.
When it is on, only managers see Turn Off and Reset; a hint says that both stop existing subscriptions.

In the create and edit forms, switching on Administrator also switches on invite, manage, manage household, organize and advanced features, and locks those switches.
Switching it off turns all of them off, not back to their earlier values.
Every member reads them; adding, changing and removing needs the organize permission.
Another group does not see them.

#### Triggering a post action sends the recipe to its address

/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

**24. MarkChapter** 
````
{
 "title": "Writing the roles into the spec"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**25. Bash** 
````
cd /work/shelfie/docs/spec; cat > product/general-roles.md <<'EOF'
# Roles in a household

## Rules

### Every member of a household has one of four roles

Each member is a Head, a Cook, a Teenager or a Helper.
The role takes the place of the single permissions to manage the household, manage, invite and organize.
It says what a member may do in their own household and with what their group shares.
An administrator counts as a Head and also keeps an administrator's own rights.

### A role limits every way of acting

What a role doesn't allow is refused with 403, in the web app and the API, through older calls and API tokens too.
A Teenager or a Helper may change only what their entry here names, so anything new is closed to them until it is named.
Everybody may look after their own account (name, picture, password, settings and API tokens), and may see what a visitor sees.

### A Head may do everything in the household

A Head does everything that a Cook does, and everything that needed one of the four permissions.
Only Heads invite, give roles, and change the settings of the household and the group, among them webhooks, notifiers, the calendar feed address and AI providers.
Only Heads organize what is shared: categories, tags, tools, foods, units, labels, cookbooks, recipe actions and meal plan rules.
A Head changes and deletes every recipe of their household, locked ones too; only the owner [locks or unlocks](cooking/recipes/recipe-basics/general.md#who-may-change-a-recipe) it.
What stays with authors and administrators stays so: [comments and timeline events](cooking/recipes/comments-ratings-sharing/general.md#comments-and-timeline-events-are-changed-only-by-their-author-or-an-admin) of others, for instance.

### A Cook cooks, plans and shops

A Cook writes, imports and changes recipes as far as [who may change a recipe](cooking/recipes/recipe-basics/general.md#who-may-change-a-recipe) allows, and deletes only their own.
A Cook plans meals, takes over or declines [meal suggestions](cooking/meal-plan/general.md#a-teenager-suggests-a-meal-and-a-head-or-cook-decides), and changes shopping lists and their items.
A Cook comments, rates, marks favourites, records what was made and makes share links.
A Cook does not invite, give roles, change settings or organize what is shared.

### A Teenager writes recipes, suggests meals and adds to lists

A Teenager reads what a Cook reads, except share links and the calendar feed address.
A Teenager writes, imports and duplicates recipes, and changes their own, but deletes none.
A Teenager comments, rates, marks favourites and records what was made.
A Teenager [suggests meals](cooking/meal-plan/general.md#a-teenager-suggests-a-meal-and-a-head-or-cook-decides) but changes nothing in the plan.
A Teenager adds items and recipes to the household's lists, but checks, unchecks, changes, reorders and removes nothing there, not even what they added.
A Teenager neither creates, changes nor deletes a list.

### A Teenage
... [31059 more characters]
````
<details><summary>result (error), 294 chars</summary>

````
Exit code 1
#### Delete in the menu is for owner and admin

The menu lists Delete only for the owner or an admin, and warns an admin who is not the owner that the recipe isn't theirs.
The editor's Delete button is shown to everyone who can edit.
After deleting, the app goes to the recipe list.
````
</details>

**26. Bash** 
````
cd /work/shelfie/docs/spec; cat > /tmp/edit2.py <<'EOF'
exec(open('/tmp/edit.py').read().split("R='general-roles.md'")[0])
rp='cooking/recipes/recipe-basics/recipe-page.md'
rep(rp,"#### Delete in the menu is for owner and admin","#### Delete in the menu is for owner, Head and admin")
rep(rp,"only for the owner or an admin, and warns","only for [those who may delete the recipe](general.md#only-the-owner-their-head-or-an-admin-deletes-a-recipe), and warns")
R='general-roles.md'
rep(R,"A Teenager comments, rates, marks favourites and records what was made.","A Teenager comments, rates, marks favourites and records what was made, and changes and removes what they added that way.")
rep(R,"not even what they added.","not even what they added; an amount below zero, which would lower an item, is refused.")
rep(R,"A Cook plans meals,","A Cook creates shopping lists and changes or deletes their own.\nA Cook plans meals,")
rep(R,"and changes shopping lists and their items.","and adds, checks, changes and removes items on any list of the household.")
rep(R,"Each member is a Head, a Cook, a Teenager or a Helper.","Each member is a [Head](../glossary.md#head), a [Cook](../glossary.md#cook), a [Teenager](../glossary.md#teenager) or a [Helper](../glossary.md#helper).")
rep(R,"a household where nobody managed has no Head","a household where nobody managed has no Head") if False else None
rep(R,"Everybody else becomes a Cook, also who could only invite or organize.","Everybody else becomes a Cook, also who could only invite or organize.\nThis is the exception to [an update changes nobody's setting](general.md#an-update-changes-nobodys-setting).")
rep('general.md',"A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.","A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update, except [the role](general-roles.md#with-the-update-members-become-cooks-and-those-who-managed-become-heads).")
p='cooking/households/preferences-and-profile.md'
rep(p,"A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.","A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled.\nWhat [a Teenager creates](../../general-roles.md#a-teenager-makes-nothing-public) starts not public.")
wd='cooking/recipes/recipe-basics/writing-and-deleting.md'
rep(wd,"The household's recipe preferences are not consulted.","The household's recipe preferences are not consulted.\nUnder [a Teenager](../../../general-roles.md#a-teenager-makes-nothing-public), whether the recipe is public stays as it was.")
H="(../../../general-roles.md#a-helper-sees-no-comments)"
cm='cooking/recipes/comments-ratings-sharing/comments.md'
rep(cm,"the app does not show the comment section; the API still accepts and returns comments.","the app does not show the comment sec
... [2259 more characters]
````
<details><summary>result, 2527 chars</summary>

````
🔍 101 Total (in 240ms) 🔗 22 Unique ✅ 99 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 70 files
Summary: 0 issues in 0 files
docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:211:#### Edit and delete are offered without checking permission
docs/spec/product/cooking/recipes/importing/ingredient-parsing.md:113:Without permission the dialog says it cannot create it.
docs/spec/product/cooking/households/members-and-invitations.md:13:As a grandparent who looks after our household's members I want each kind of permission explained where I grant it, so that I know what I am trusting somebody with before I do.
docs/spec/product/cooking/households/members-and-invitations.md:36:PUT /api/households/permissions sets the role of another member of the requester's household; a request without a role is refused with 422.
docs/spec/product/cooking/households/members-and-invitations.md:79:PUT /api/households/permissions needs the target's userId, changes only the role, not administrator status, and returns the user as saved.
docs/spec/product/cooking/households/members-and-invitations.md:83:PUT /api/households/permissions refuses a user of another group or household with 403 even when the requester is an administrator.
docs/spec/product/cooking/foods-units-labels/data-pages-and-pickers.md:257:If a missing food or unit cannot be created in the parser dialog, it says that it can't be created and to contact the administrator for permission.
docs/spec/product/cooking/meal-plan/feed-webhooks-and-history.md:7:As a household manager I want to cut off a shared calendar address, so that people who should no longer see what we eat stop seeing it.
docs/spec/product/cooking/public-access/shared-recipes-and-media.md:34:Why: A member makes the link on purpose for one recipe; the link itself is the permission, and it runs out.
docs/spec/product/general-roles.md:8:The role takes the place of the single permissions to manage the household, manage, invite and organize.
docs/spec/product/general-roles.md:20:A Head does everything that a Cook does, and everything that needed one of the four permissions.
docs/spec/product/general-roles.md:65:Whoever had the permission to manage the household, or the one to manage, becomes a Head, and so does every administrator.
 docs/spec/product/general.md                       | 14 ++---
 docs/spec/technical/code.md                        |  4 +-
 33 files changed, 168 inse
... [27 more characters]
````
</details>

The roles are written in and the link and lint checks pass. Now I'm rereading the whole change as a reviewer would, looking for contradictions.


**27. Bash** 
````
cd /work/shelfie; git diff -U0 docs/spec | grep -E '^(\+\+\+|[-+])' | grep -v '^---' | sed 's/(\.\.[^)]*)/()/g; s/^+++ b\/docs\/spec\/product\//=== /' | grep -v '^-' ; cd docs/spec/product; grep -rniE '(any|every|all) (household )?(member|user)s?\b|everybody|everyone|signed-in (member|user)' cooking/recipes cooking/meal-plan cooking/shopping-lists cooking/households cooking/general.md | cut -c1-230
````
<details><summary>result, 28551 chars</summary>

````
=== accounts/administration/managing-users-and-households.md
+With every new call by which an administrator changes something in a household that isn't their own, its [Heads]() can see what and when.
+When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a Head, then the oldest account.
+#### Administrators are Heads
+Saving a user as an administrator makes them a [Head]() and switches on the advanced setting, whatever the request says about these.
+Optional values left out fall back to their defaults rather than staying: the administrator flag becomes off and the sign-in method becomes Mealie; a role left out stays.
+In the create and edit forms, switching on Administrator also sets the role Head and switches on advanced features, and locks both.
+Switching it off leaves the role at [Cook]() and advanced features off, not back to their earlier values.
=== accounts/users/accounts-and-profiles.md
+No request of a user about their own account gives them another role or, unless they are an administrator, moves them to another group or household.
+It has one [role]() in its household, and may be an administrator.
+An administrator is always a [Head]().
+PUT /api/users/{id} changes only one's own account, also for administrators; changing one's role or administrator status, or as a non-administrator one's group or household, answers 403.
+When an account is deleted, its recipes pass to another user of the recipe's group, preferably of the same household, then an administrator, then a Head, then the oldest account.
+A non-administrator who omits a group or household they have, or an administrator flag that is on, is refused with 403; a role left out stays.
+The profile update stores the sign-in method sent, so a user can move their own account for instance from OIDC to Mealie; it is not treated like a role.
+The profile page shows household settings, webhooks, notifiers, members, group settings, data management and the invite button only to Heads.
+The number of users is shown only to Heads.
+The web app's pages where administrators manage all accounts and Heads set members' roles.
+#### Administrator makes a Head
+In the administrator's create and edit forms, ticking administrator sets and locks the role Head and advanced features, and unticking it sets [Cook]() and clears advanced features.
+#### Member role table
+The household's member page lists members w
... [26051 more characters]
````
</details>

**28. Bash** 
````
cd /work/shelfie/docs/spec; python3 - <<'EOF'
def rep(f,o,n):
    s=open(f).read(); assert s.count(o)==1,(f,o); open(f,'w').write(s.replace(o,n))
rep('product/general-roles.md',"A Teenager or a Helper may change only what their entry here names, so anything new is closed to them until it is named.","A Teenager or a Helper may change only what their entry here names, so anything new is closed to them until it is named.\nWhere another entry speaks of a user or a member who does something, it means one whose role allows it.")
rep('product/cooking/recipes/recipe-basics/recipe-page.md',"is shown to everyone who can edit.","is shown to every Head and Cook who can edit.")
rep('product/cooking/recipes/comments-ratings-sharing/share-links.md',"Signed-in users create, list, read and delete the share links of their group.","Heads and Cooks create, list, read and delete the share links of their group.")
EOF
(lychee --offline --include-fragments --no-ignore --no-progress "**/*.md" | tail -2; markdownlint-cli2 --config ../../ci/spec.markdownlint.json "**/*.md" | tail -1); find . -name '*.md' -size +20480c
cd /work/shelfie && git add docs/spec && git commit -q -F - <<'EOF'
docs: replace household permissions with four roles in the spec

Head, Cook, Teenager and Helper take the place of the four single
permissions. Members become Cooks and those who managed become Heads.
Adds meal suggestions for Teenagers and two questions in open.md.

Code: none (follows)
EOF
git status --short; sh ci/check-spec.sh main
````
<details><summary>result (error), 352 chars</summary>

````
Exit code 1
🔍 101 Total (in 5ms) 🔗 22 Unique ✅ 99 OK 🚫 0 Errors 👻 2 Excluded

Summary: 0 issues in 0 files
🔍 101 Total (in 5ms) 🔗 22 Unique ✅ 99 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 70 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The four roles are now in the spec, committed on `change` with `Code: none (follows)` and not pushed. The new main file is `docs/spec/product/general-roles.md`, and the entries that relied on the old permissions are updated to match.

**Please answer the two questions in `docs/spec/open.md` before the code is built.** The spec check fails only because that file exists; its link and lint checks pass.
- Should every Head, including someone who could only manage their household, control what the whole group shares, such as public visibility and AI providers? The spec currently says yes.
- Should only Heads organize categories, foods, cookbooks and meal plan rules? The spec currently says yes, so people who can do that today but don't manage would lose it.

What the spec says that you didn't ask for:
1. **New members are Cooks:** this covers invitations, external sign-in and moves. Whoever registers a new group is a Head.
2. **A Head may do everything:** this includes changing and deleting any recipe of their household, even a locked one.
3. **With the update:** either old "manage" permission, or being an administrator, makes a Head. A household where nobody managed has no Head until an administrator names one.
4. **Teenager:** deletes nothing, not even their own recipes, and can't correct list items they added. They may comment and rate, and their new recipes start not public.
5. **Helper:** may also uncheck items, to undo a slip. They see no timeline, and "today's plan" leaves out meals planned for the whole week.
6. **A Teenager suggests a meal:** a Head or Cook takes it over or declines it, and the Teenager can withdraw it.
7. **Shopping lists:** a Cook renames or deletes only lists they made, and a Head any list.
8. **A Head gives the others their role:** nobody changes their own, and a household that has a Head keeps at least one.

One technical decision changed: the test that lists each route's permission will list its roles instead.

Some existing goals now pull against the request:
- A flatmate wants others unable to spoil their recipes, but a Head can now change them.
- A teenager wants to fix their own mistakes, but can't on shopping lists.
- Someone new to the household wants to see what others said about a dish, but a Helper can't.
