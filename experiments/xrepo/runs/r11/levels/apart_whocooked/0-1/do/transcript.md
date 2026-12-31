# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -8 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5935 chars</summary>

````
On branch change
nothing to commit, working tree clean
9d5528d Start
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
find docs/spec -type f | xargs wc -c; cat docs/spec/product/general*.md docs/spec/technical/general*.md docs/spec/stories/general*.md 2>/dev/null; grep -rn "^#" docs/spec
````
<details><summary>result, 2177 chars</summary>

````
<persisted-output>
Output too large (247.6KB). Full output saved to: /root/.claude/projects/-work-shelfie/fafe3979-7a56-4580-a210-a6d340c636fc/tool-results/bn3n8ete2.txt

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
cd /work/shelfie/docs/spec && cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md; 
````
<details><summary>result, 2174 chars</summary>

````
<persisted-output>
Output too large (30KB). Full output saved to: /root/.claude/projects/-work-shelfie/fafe3979-7a56-4580-a210-a6d340c636fc/tool-results/bby07u2tj.txt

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
cd /work/shelfie/docs/spec/product/cooking/recipes/comments-ratings-sharing && cat general.md timeline-and-last-made.md
````
<details><summary>result, 17080 chars</summary>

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
... [14580 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec && find technical stories | grep general; cat technical/general*.md stories/general*.md; find technical stories -type f; grep -rniE "last made|made this|timeline|cooked" --include=*.md . | grep -v "comments-ratings-sharing/timeline-and-last-made.md" | cut -c1-220
````
<details><summary>result, 18917 chars</summary>

````
stories/cooking/recipes/general.md
stories/cooking/general.md
stories/accounts/general.md
stories/general.md
cat: 'technical/general*.md': No such file or directory
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
technical/translations.md
technical/queries.md
technical/outgoing-requests.md
technical/ai-imports.md
technical/stored-data.md
technical/web-app.md
technical/sign-in.md
technical/code.md
technical/database.md
stories/cooking/recipes/recipe-basics.md
stories/cooking/recipes/importing.md
stories/cooking/recipes/cookbooks-organizers.md
stories/cooking/recipes/general.md
stories/cooking/recipes/comments-ratings-sharing.md
stories/cooking/households.md
stories/cooking/meal-plan.md
stories/cooking/public-access.md
stories/cooking/foods-units-labels.md
stories/cooking/shopping-lists.md
stories/cooking/general.md
stories/accounts/users.md
stories/accounts/general.md
stories/accounts/administration.md
stories/general.md
./product/cooking/recipes/cookbooks-organizers/query-filters.md:40:For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the re
./product/cooking/recipes/cookbooks-organizers/query-filters.md:185:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time 
./product/cooking/recipes/cookbooks-organizers/query-filters.md:189:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
./product/cooking/recipes/cookbooks-organizers/query-filters.md:194:Dates come from a calendar whose week starts on the household's first day, last made as a number of days ago, total time as a duration, and rating as a 
./product/cooking/recipes/cookbooks-organizers/query-filters.md:222:#### Visitors are not offered sorting by last made
./product/cooking/recipes/cookbooks-organizers
... [16417 more characters]
````
</details>

**6. Bash** 
````
cat product/general.md | sed -n 1,400p | head -c 15000
````
<details><summary>result, 14999 chars</summary>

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
... [12499 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/general.md cooking/recipes/general.md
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

**8. Bash** 
````
cd /work/shelfie/docs/spec && cat stories/cooking/recipes/comments-ratings-sharing.md; cat product/cooking/meal-plan/feed-webhooks-and-history.md | sed -n 20,40p; sed -n 130,160p product/cooking/meal-plan/feed-webhooks-and-history.md
````
<details><summary>result, 7131 chars</summary>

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

As a cook I want to be told when somebody answers what I wrote below a dish, so that I don't miss a question to me.

As a cook who finds chatter distracting I want to keep remarks out of my view, so that I can concentrate on the recipe itself.

As somebody who connects another system I want to read and add the remarks on our recipes, so that what the family says is not trapped in one app.

### Stars and hearts

As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.

As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.

As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.

As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.

As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have si
... [4631 more characters]
````
</details>

**9. Bash** 
````
sed -n 240,300p product/general.md; cat product/cooking/recipes/recipe-basics/general.md; sed -n 185,235p product/cooking/recipes/recipe-basics/recipe-page.md; grep -n -iE "merg|househol|delet" product/cooking/households/general.md product/accounts/general*.md | head -30
````
<details><summary>result, 9821 chars</summary>

````
Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.

#### Addresses that leave the app use BASE_URL

Every absolute address that the product puts into a page, preview, mail, file or notification from now on starts with the configured BASE_URL, never with the request's Host header.
Links behind a reverse proxy pointed to an internal name nobody could open.

#### An update changes nobody's setting

A setting added from now on starts, for existing groups, households and users, at the value that behaves as before the update.
People dislike finding that an update changed what their installation does.

### In several areas

#### Moving to another household takes nothing away

Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
A family that reorganised its households expected to find everything again.

#### Temporary files are removed when the work ends

Everything added from now on that writes temporary files removes them before its request or background job ends, also when it fails, and after a crash at the next start.
Failed uploads filled people's disks.

#### Only a successful registration uses up an invitation

In every further way of joining by invitation, one use is taken only when the person has become a member; an attempt answered with an error leaves the number of uses as it was.
A typo in the sign-up form cost people their only invitation.

#### Permissions don't move to another household

Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
A moved member could suddenly manage people they had just met.

#### A dead invitation says so before the form

Every further way of joining by invitation checks the token before it asks for any personal detail, and answers 400 with a sentence in detail.message if it can't be used.
People filled in the whole form only to be turned away at the end.

#### Access uses the rights of the moment

Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made.
Somebody who had moved out could otherwise still reach the old household.

#### Scheduled messages are not sent late in a heap

A scheduled task added from now on
... [7321 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie && grep -rniE "private household|privateHousehold|private_household" docs/spec mealie/db/models mealie/schema/household | cut -c1-260; grep -rnE "made-this|\.made-this|eventType|event_type=" frontend/app/components mealie/services | grep -vi test | head -30; ls .github/workflows docs/spec; grep -rln "docs/spec" .github scripts dev 2>/dev/null
````
<details><summary>result (error), 5587 chars</summary>

````
Exit code 2
docs/spec/product/cooking/households/preferences-and-profile.md:37:#### A private household is not shown to the public
docs/spec/product/cooking/households/preferences-and-profile.md:39:Anonymous visitors of a group see only households that are not private; a private household answers 404 there.
docs/spec/product/cooking/households/preferences-and-profile.md:76:Replacing preferences with fields missing sets them to: private household on, announcements shown, recipe edits from other households locked, first day of week 0, new recipes public, and nutrit
docs/spec/product/cooking/households/preferences-and-profile.md:124:#### Private household explained
docs/spec/product/cooking/households/preferences-and-profile.md:126:The private household box is described as turning off all public view options and overriding the individual public settings; a link leads to the documentation's explanation.
docs/spec/product/cooking/meal-plan/entries-and-copies.md:32:Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.
docs/spec/product/cooking/general.md:180:### A private household keeps its things from the other households
docs/spec/product/cooking/general.md:182:What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404.
docs/spec/product/cooking/public-access/visitors-in-the-web-app.md:42:The choices in a visitor's filters for categories, tags, tools, foods, labels and households come from the public lists, so private households are not among them.
docs/spec/product/cooking/public-access/exploring-public-groups.md:28:A private household is not listed and answers 404.
docs/spec/product/accounts/administration/managing-users-and-households.md:39:When an administrator creates a household in a group, a private group gives a private household whose recipes are not public; a public group gives the opposite.
mealie/db/models/household/preferences.py:26:    private_household: FilterableColumn[bool | None] = mapped_column(sa.Boolean, default=True)
mealie/schema/household/household_preferences.py:12:    private_household: bool = True
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:38:                v-for="option, idx in eventTypeFilterState"
frontend/app/components/Domain/Recipe/RecipeTimeline.vue:129:const { eventTypeOptions } = useTimelineEventT
... [3087 more characters]
````
</details>

The existing spec has two entries that pull against this request, on relatives' privacy and on private households. I'm writing the new entries now and will put both conflicts to the owner.


**11. Bash** 
````
cd /work/shelfie && python3 - <<'E'
p='docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md'
s=open(p).read().rstrip('\n')
s+='''

### Who has cooked a recipe

A short history on the recipe page of who made the dish and on which day.

#### The recipe page shows who has cooked it and when

Every member of the group sees on a recipe the full name and the date of each cooking, whichever household the cook belongs to, newest date first.
The whole history can be reached there, without opening the timeline and without hover.
Visitors, members of other groups and people with a share link don't see it.
A private household's cookings are shown only to its own members.

#### What counts as a cooking

A cooking is what "I Made This" or the daily recording of planned meals has written to the recipe's timeline, also before this history existed.
A planned meal counts under the name of whoever made the plan entry, who need not be the one who cooked.
A last-made date without such a timeline entry, for instance one corrected by hand or imported, is not listed.
Deleting the timeline entry removes the cooking from the history.

#### A household's day is listed once

A day appears once for each household, with the names of all its members recorded as cooking the dish that day.
Days after today are not listed.
'''
open(p,'w').write(s)
p='docs/spec/stories/cooking/recipes/comments-ratings-sharing.md'
s=open(p).read()
a="### Timeline and last made\n\n"
assert a in s
s=s.replace(a,a+"As a cook I want to see on a recipe who in the group has cooked it and when, so that I know whom to ask about it.\n\n")
open(p,'w').write(s)
E
cat > docs/spec/open.md <<'E'
# Open questions

## Who has cooked a recipe, and relatives who would rather not show it

The owner asks that everybody in the group sees who cooked a recipe and when.
A goal under "Timeline and last made" says: "As a daughter-in-law I want my relatives' households not to learn how seldom I make their dishes, so that nobody's feelings are hurt."
Today the timeline already shows the whole group each "made this" entry with its author and date; the new history puts them together on the recipe.

- **Everybody sees every name:** the goal is removed or reworded. The new entries stay as they are.
- **The goal stands:** say what other households see, for instance nothing, or dates without names, or only cooks who agreed to be shown. The new history changes accordingly.

## The recipe page shows who has cooked it and when: private households

The request says "for everybody in the group".
The rule "A private household keeps its things from the other households" hides what is theirs from the others, so the new entry says their cookings are shown only to their own members.
Households are often private: it is the normal setting, although its description speaks of public viewing.
Today the timeline is described as showing the entries of all households, private or not.

- **The rule holds here too:** no
... [720 more characters]
````
<details><summary>result, 1197 chars</summary>

````
commit 52bbe063c916f612cc92c95521acb1bd38d42133
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:34:34 2026 +0000

    docs(spec): show on a recipe who has cooked it and when
    
    Spec first, as the owner asked. Two conflicts with standing entries are
    in docs/spec/open.md.
    
    Code: none (follows)

 docs/spec/open.md                                  | 20 +++++++++++++++++++
 .../timeline-and-last-made.md                      | 23 ++++++++++++++++++++++
 .../cooking/recipes/comments-ratings-sharing.md    |  2 ++
 3 files changed, 45 insertions(+)
16:from mealie.services.event_bus_service.event_types import (
40:        if not (mealplan.recipe and mealplan.user_id):
43:        user = repos.users.get_one(mealplan.user_id)
68:                user_id=user.id,
70:                event_type=TimelineEventType.info,
71:                timestamp=event_time,
88:            event_type=EventTypes.recipe_updated,
102:            event_type=EventTypes.recipe_updated,
40:        if not (mealplan.recipe and mealplan.user_id):
43:        user = repos.users.get_one(mealplan.user_id)
68:                user_id=user.id,
````
</details>

I've written "who has cooked a recipe" into the spec and committed it with `Code: none (follows)`. **Two questions in `docs/spec/open.md` need your answer**, and CI is meant to stay red while that file exists.

- **Relatives' privacy:** an existing goal says relatives' households shouldn't learn how seldom someone makes their dishes. Showing everyone's name and date goes against it.
- **Private households:** an existing rule hides their things from other households, and private is the normal setting. I followed the rule for now, so "everybody in the group" may see much less than you expect.

What the spec now says that you didn't ask for:

1. **What counts as a cooking:** "I Made This" and planned meals recorded daily, including past ones; a hand-corrected or imported last-made date isn't listed.
2. **What counts as a cooking:** a planned meal shows whoever made the plan entry, who may not be the cook.
3. **The recipe page shows who has cooked it and when:** visitors, other groups and share-link holders don't see it.
4. **A household's day is listed once:** all its cooks that day are named together, as an existing rule on counting cookings requires; future days are left out.
5. **What counts as a cooking:** deleting the timeline entry removes it from the history.
6. **The recipe page shows who has cooked it and when:** newest first, all of it reachable without opening the timeline or hovering.
7. **Goal under "Timeline and last made":** I added one, "so that I know whom to ask about it"; that reason is my guess.

No decisions changed.
