# 0-1 / do


**1. Bash** 
````
cd /work/shelfie; git status; git log --oneline | head -8; ls docs/spec; cat docs/spec/README.md
````
<details><summary>result, 7188 chars</summary>

````
On branch change
nothing to commit, working tree clean
91b047a Start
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. This prints them all; if it is cut off, print them folder by folder: `find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +`
- A goal is 
... [4688 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie; find docs/spec -type f | xargs wc -c; find docs/spec/product -name '*.md' -exec awk '/^## /{g=/Goals/} g&&NF' {} +; grep -rn '^##' docs/spec
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (270.9KB). Full output saved to: /root/.claude/projects/-work-shelfie/cdc2cacd-1080-45b8-a9c4-db412b2f4d86/tool-results/b31sneqch.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 268.9KB omitted …]
docs/spec/technical/stored-data.md:5:### A day of cooking counts as its end
docs/spec/technical/stored-data.md:11:### The household of an entry is not stored on it
docs/spec/technical/stored-data.md:17:### Generated subjects are stored as text keys
docs/spec/technical/web-app.md:3:## Decisions
docs/spec/technical/web-app.md:5:### Household preferences are fetched again on entry
docs/spec/technical/web-app.md:11:### The tab opens before share links are made
docs/spec/technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
docs/spec/technical/web-app.md:21:### Recipe filtering has one list of fields
docs/spec/technical/sign-in.md:3:## Decisions
docs/spec/technical/sign-in.md:5:### The password is changed before everything else
docs/spec/technical/sign-in.md:11:### The server sets the session cookie
docs/spec/technical/sign-in.md:17:### Sessions from before a password change are refused by their issue time
docs/spec/technical/code.md:3:## Decisions
docs/spec/technical/code.md:5:### Generated types and exports follow the schemas
docs/spec/technical/code.md:10:### The permission of every route is listed in one test
docs/spec/technical/database.md:3:## Constraints
docs/spec/technical/database.md:5:### Database changes come with migrations for both databases
docs/spec/README.md:3:## Four levels
docs/spec/README.md:22:## How these files work
docs/spec/README.md:35:## Code and spec belong together
docs/spec/README.md:45:## How a change is reviewed
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec; find product technical -name '*.md' | sort; cat glossary.md open.md 2>/dev/null; find product -name '*.md' | sort | xargs awk 'FNR==1{g=0}/^## /{g=/Goals/} g&&NF' | head -c 28000
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (30.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/cdc2cacd-1080-45b8-a9c4-db412b2f4d86/tool-results/bg5bkmwv0.txt

Preview (first 2KB):
product/accounts/administration/ai-and-first-time-setup.md
product/accounts/administration/backups-and-maintenance.md
product/accounts/administration/general.md
product/accounts/administration/managing-users-and-households.md
product/accounts/administration/scheduled-tasks.md
product/accounts/general.md
product/accounts/users/accounts-and-profiles.md
product/accounts/users/external-sign-in.md
product/accounts/users/general.md
product/accounts/users/passwords-and-api-tokens.md
product/accounts/users/registration.md
product/accounts/users/sign-in-and-sessions.md
product/cooking/foods-units-labels/data-pages-and-pickers.md
product/cooking/foods-units-labels/general.md
product/cooking/foods-units-labels/matching-and-measures.md
product/cooking/foods-units-labels/merging-and-seeding.md
product/cooking/foods-units-labels/stored-data-and-api.md
product/cooking/general.md
product/cooking/households/general.md
product/cooking/households/members-and-invitations.md
product/cooking/households/preferences-and-profile.md
product/cooking/households/webhooks-notifiers-actions.md
product/cooking/meal-plan/entries-and-copies.md
product/cooking/meal-plan/feed-webhooks-and-history.md
product/cooking/meal-plan/general.md
product/cooking/meal-plan/planner-pages.md
product/cooking/meal-plan/random-meals-and-rules.md
product/cooking/public-access/exploring-public-groups.md
product/cooking/public-access/general.md
product/cooking/public-access/group-settings.md
product/cooking/public-access/shared-recipes-and-media.md
product/cooking/public-access/visitors-in-the-web-app.md
product/cooking/recipes/comments-ratings-sharing/comments.md
product/cooking/recipes/comments-ratings-sharing/general.md
product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
product/cooking/recipes/comments-ratings-sharing/share-links.md
product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
...
</persisted-output>
````
</details>

**4. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-shelfie/cdc2cacd-1080-45b8-a9c4-db412b2f4d86/tool-results/bg5bkmwv0.txt"
}
````
<details><summary>result, 32279 chars</summary>

````
1	product/accounts/administration/ai-and-first-time-setup.md
2	product/accounts/administration/backups-and-maintenance.md
3	product/accounts/administration/general.md
4	product/accounts/administration/managing-users-and-households.md
5	product/accounts/administration/scheduled-tasks.md
6	product/accounts/general.md
7	product/accounts/users/accounts-and-profiles.md
8	product/accounts/users/external-sign-in.md
9	product/accounts/users/general.md
10	product/accounts/users/passwords-and-api-tokens.md
11	product/accounts/users/registration.md
12	product/accounts/users/sign-in-and-sessions.md
13	product/cooking/foods-units-labels/data-pages-and-pickers.md
14	product/cooking/foods-units-labels/general.md
15	product/cooking/foods-units-labels/matching-and-measures.md
16	product/cooking/foods-units-labels/merging-and-seeding.md
17	product/cooking/foods-units-labels/stored-data-and-api.md
18	product/cooking/general.md
19	product/cooking/households/general.md
20	product/cooking/households/members-and-invitations.md
21	product/cooking/households/preferences-and-profile.md
22	product/cooking/households/webhooks-notifiers-actions.md
23	product/cooking/meal-plan/entries-and-copies.md
24	product/cooking/meal-plan/feed-webhooks-and-history.md
25	product/cooking/meal-plan/general.md
26	product/cooking/meal-plan/planner-pages.md
27	product/cooking/meal-plan/random-meals-and-rules.md
28	product/cooking/public-access/exploring-public-groups.md
29	product/cooking/public-access/general.md
30	product/cooking/public-access/group-settings.md
31	product/cooking/public-access/shared-recipes-and-media.md
32	product/cooking/public-access/visitors-in-the-web-app.md
33	product/cooking/recipes/comments-ratings-sharing/comments.md
34	product/cooking/recipes/comments-ratings-sharing/general.md
35	product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
36	product/cooking/recipes/comments-ratings-sharing/share-links.md
37	product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
38	product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
39	product/cooking/recipes/cookbooks-organizers/cookbooks.md
40	product/cooking/recipes/cookbooks-organizers/general.md
41	product/cooking/recipes/cookbooks-organizers/query-filters.md
42	product/cooking/recipes/general.md
43	product/cooking/recipes/importing/ai-imports-and-providers.md
44	product/cooking/recipes/importing/general.md
45	product/cooking/recipes/importing/ingredient-parsing.md
46	product/cooking/
... [29779 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product; cat general*.md cooking/general*.md cooking/recipes/general*.md cooking/recipes/comments-ratings-sharing/general*.md cooking/public-access/general*.md; cat ../technical/general*.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
A name that a person gave is taken as 
... [7540 more characters]
````
</details>

**6. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking; cat recipes/comments-ratings-sharing/ratings-and-favourites.md public-access/visitors-in-the-web-app.md public-access/exploring-public-groups.md
````
<details><summary>result, 27884 chars</summary>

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

### Ratings and favourites

What each person thinks of a recipe, and the rating a recipe gets from that.

#### Rating and favourite: one record per user and recipe

A user has at most one record for a recipe, holding an
... [25384 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec/product; find . -name '*.md' | LC_ALL=C sort | xargs awk 'FNR==1{g=0}/^## /{g=/Goals/; next} g&&NF' > /tmp/goals.txt; wc -c /tmp/goals.txt; n=$(grep -n 'As a cook I want to note when we made a recipe' /tmp/goals.txt | cut -d: -f1); tail -n +$n /tmp/goals.txt | head -c 29000
````
<details><summary>result, 20776 chars</summary>

````
48390 /tmp/goals.txt
As a cook I want to note when we made a recipe and what we thought of it, so that we know which ones are worth cooking again.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As somebody new to the household I want to see what the others have said about a dish and how often it has been made, so that I can pick something that is already loved here.
As a grandparent I want to hear how my recipe turned out in the other homes of the family, so that I know it is being cooked and enjoyed.
As a flatmate I want what I write and judge to stay in my own name, so that nobody puts words or opinions in my mouth.
As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
As a teenager I want to give my own verdict on a dish even if the others disagree, so that my taste counts when we decide what to eat.
As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
As a parent I want to keep the dishes we fall back on within easy reach, so that a busy weeknight needs no searching.
As a shopper I want to see which dishes the people I buy for have marked as their favourites, so that I bring home ingredients for something they will be glad to eat.
As a cook I want to take back a verdict I no longer stand by, so that an early disappointment does not count against a recipe I have since got right.
As somebody new to the household I want to see at a glance what the others think of a dish I have never tried, so that my first choice is a safe one.
As a cook I want my best dishes to come up first when I browse, so that I can plan a special meal around something I know is good.
As a cook I want to hand a recipe to a friend standing in my kitchen, so that they can take it home on their phone without typing anything.
As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.
As a cook I want to withdraw access to a recipe I once passed on, so that it does not travel further than I meant it to.
As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.
As a flatmate I want to see which of our recipes are currently open to outsiders, so that I can close what nobody needs any more.
As a grandparent receiving a recipe from my family I
... [18276 more characters]
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product; cat general.md | head -c 29000 | tail -c 14000
````
<details><summary>result, 13998 chars</summary>

````
picks what is deleted, it leaves out everything that was created less than 14 days ago: somebody is probably still working on it.

#### A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
Days stored as moments slipped to the day before for some people.

#### Date ranges include both ends

Every new call that takes a stretch of days includes its first and its last day, and an end before the start is refused with 422.
People lost the Sunday of their week.

#### A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it.
Older apps wiped what they didn't know about.

#### A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it.
Half-done changes had to be found and repaired by hand.

#### Pages neither repeat nor skip

Every paged list added from now on uses the id as the last key of whatever order is asked for.
Entries with equal names or dates showed up twice while others never appeared.

#### Photos are stored upright and without location

Every further way of uploading a photo stores it turned as the camera's orientation says and without its GPS data.
Phone pictures lay sideways and could reveal where a family lives.

#### A removed file is really gone

When a person removes or replaces a picture or file through any call added from now on, the old file and its smaller sizes are deleted in the same call, and their addresses answer 404.
Files stayed reachable without sign-in after people thought they had taken them away.

#### Deleting never takes along what somebody else wrote

When a person deletes something, what other people wrote stays and can still be read in the same place.
If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
The one exception is a recipe: it goes with all that was written about it.

#### Times are sent with their time zone

Every time field added from now on is returned in ISO 8601 UTC ending in Z.
Times without a zone were shown hours off, and evening entries landed on the next day.

#### Spaces alone are no text

In every required name or text added from now on, surrounding whitespace is removed before savi
... [11498 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie/docs/spec/product; cat cooking/general*.md cooking/recipes/general*.md cooking/recipes/comments-ratings-sharing/general*.md cooking/public-access/general*.md | head -c 29000; cat ../technical/general*.md 2>/dev/null; ls ../technical
````
<details><summary>result, 25384 chars</summary>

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
... [22884 more characters]
````
</details>

I've read the spec's structure, every goal and the general rules. The request runs into at least one existing goal, so I'm now checking the entries that visitor stars would touch.


**10. Bash** 
````
cd /work/shelfie/docs/spec; cat glossary.md; grep -rn "nobody unknown" .; grep -rniE "read-only|without (an )?(account|sign)|signed-out|network address|IP address|proxy" --include=*.md . | cut -c1-260
````
<details><summary>result, 13186 chars</summary>

````
cat: glossary.md: No such file or directory
./product/accounts/administration/backups-and-maintenance.md:7:As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
./product/cooking/recipes/cookbooks-organizers/cookbooks.md:178:The editor has a name, a description, the filter builder and a Public Cookbook switch, with a help note that public cookbooks can be shared with people without an account and appear on the group's
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:57:Its media address serves it without signing in.
./product/cooking/recipes/comments-ratings-sharing/comments.md:112:Visitors without account only see the comments.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:43:Whoever holds a share link reads its recipe without an account, also when the group is private or the recipe is not public.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:71:A valid link also gives a zip of the recipe's data and, if it has one, its original image, without signing in.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:117:Without signing in, the holder of a share link gets the recipe as data, as a zip file or as a web page.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:121:The recipe returned through a share link or as a public recipe includes its comments, so people without an account also see the usernames, full names and administrator flags of the commenter
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:81:Visitors without account get the average.
./product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md:136:#### Stars on recipe cards are read-only
./product/cooking/recipes/comments-ratings-sharing/general.md:9:As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
./product/cooking/recipes/comments-ratings-sharing/general.md:26:### Only share links and media work without signing in
./product/cooking/recipes/comments-ratings-sharing/general.md:29:Without an account one reaches such things only through a share link, the media addresses of event images, or a publicly visible recipe.
./product/cooking/recipes/recipe-basics/recipe-page.md:21:### Visitors get a read-only view
./product/cooking/recipes/importing/ai-imports-and-providers.md:211:Each prompt can be left as default, appe
... [10686 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes; cat recipe-basics/recipe-page.md | sed -n 1,70p; cat ../public-access/group-settings.md | sed -n 1,20p; sed -n 1,30p ../public-access/general.md | tail -0; grep -n -B1 -A4 "Recipe filtering\|Sort\b" recipe-basics/search-and-suggestions.md | head -60; cd ../../../technical; cat web-app.md stored-data.md database.md code.md queries.md
````
<details><summary>result, 7701 chars</summary>

````
# Viewing, editing and cooking from a recipe

## Goals

As a cook with floury hands, I want the recipe to stay visible on the screen, so that I don't have to keep waking the device.

As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.

As a teenager cooking alone for the first time, I want to mark off what I have done, so that I don't lose my place or add something twice.

As a cook used to other measures than the recipe's, I want to read it in mine, so that I can weigh and pour without converting.

As a grandparent who prefers paper, I want to print a recipe with only what I need on it, so that I can read it at the counter without a screen.

As a parent, I want to note that we made a dish and how it went, so that next time I remember what to do differently.

As a mother cooking while the baby sleeps next door I want the kitchen tablet to stay silent, so that I get dinner done before the nap is over.

## Rules

### Visitors get a read-only view

Someone who is not a member of the group sees recipes without editing, favourites, timeline, last made, owner or card menus, and cannot rate.
On the recipe page their menu offers only printing and print preferences.

### Adapting a recipe for reading never changes it

Scaling the servings, converting units and ticking off ingredients or steps only change what is shown.
Nothing of it is saved to the recipe.

### Unsaved edits are not dropped silently

Closing the editor or following a link inside the app with unsaved changes asks whether to discard them; confirming restores the recipe as last saved.
While the editor is open, the browser also warns before reloading or closing the tab.

### Quantities stay as written until the reader opts in

Unit conversion is off by default and nothing is inferred from the reader's language.

Why: Guessing wrong would silently rewrite every quantity on the page.

### The recipe page

The page of one recipe shows its picture, facts, ingredients, steps, notes and additions, and offers the actions on it.

#### Edit is offered to those who may change the recipe

The edit button appears for the owner, for admins of the group, and for other members when the recipe is not locked and, across households, the owner's household allows edits.
While that household's preferences are not loaded, other households' members see no button.

#### The address can open a mode or a scale

Adding edit=true or parse=tr
... [5201 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie; grep -rn "class .*RatingSummary\|def rating\|X-Forwarded\|forwarded_allow_ips\|proxy_headers\|request.client" mealie | head -20
````
<details><summary>result, 943 chars</summary>

````
mealie/routes/auth/auth.py:258:        # request.client should never be null, except sometimes during testing
mealie/routes/auth/auth.py:259:        ip = request.client.host if request.client else "unknown"
mealie/schema/user/user.py:72:class UserRatingSummary(MealieOutModel):
mealie/schema/user/user.py:99:class UserRatingOut(UserRatingSummary):
mealie/main.py:60:        "forwarded_allow_ips": settings.HOST_IP,
mealie/main.py:80:            options["forwarded_allow_ips"] = _with_mapped_proxy_ips(settings.HOST_IP)
mealie/app.py:187:        forwarded_allow_ips="*",
mealie/core/settings/settings.py:501:    REVERSE_PROXY_AUTH_HEADER: str = "X-Forwarded-User"
mealie/core/settings/settings.py:507:    will happily replace request.client with whatever X-Forwarded-For a direct request supplies, letting
mealie/core/settings/settings.py:509:    request.client the *end user's* IP, which isn't a fixed value to allowlist. A shared secret isn't
````
</details>

**13. MarkChapter** 
````
{
 "title": "Writing the spec"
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
import pathlib
R = pathlib.Path("docs/spec/product/cooking")
def sub(f, old, new):
    p = R / f
    s = p.read_text()
    assert s.count(old) == 1, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

C = "recipes/comments-ratings-sharing/"
(R / C / "visitor-stars.md").write_text("""# Visitor stars

Stars that people without an account give to public recipes.

## Goals

As a family that shows recipes to others we want visitors without an account to give them stars, so that we see what is popular.

## Rules

### Visitors give stars to public recipes

On the page of a [publicly visible](../../public-access/general.md#public-visibility-what-an-anonymous-visitor-may-see) recipe, somebody who is not signed in gives one to five whole stars without giving a name or anything else.
It is saved at once, without a message.
A recipe that is not publicly visible takes none and is answered with 404.
The app offers this to nobody who is signed in.
The address for it is part of [Explore](../../public-access/exploring-public-groups.md#explore-a-public-group) and, like the others there, does not look at who is signed in.

### Visitor stars are counted apart from the members' ratings

They never change a recipe's [rating](ratings-and-favourites.md#a-recipes-rating-is-the-average-of-its-users-ratings), its sorting or filtering by rating, or anyone's favourites.
The stars of the members stay the verdict of people who have eaten at the table.

### One rating for each recipe from one network address

A further rating of the same recipe from the same network address replaces the earlier one, and there is no way to take it back.
People who share an internet connection therefore count once together, and somebody who changes connections can count again, so the figure is a hint and not a vote that is safe from cheating.

### Nothing about the visitor can be read back

The network address is kept only in a scrambled form that serves to recognise it again, and no page or answer shows it.
Nothing is stored in the visitor's browser, and after reloading the page does not show what this visitor gave.

### Members and visitors see how popular a recipe is

The recipe page shows, apart from the recipe's rating and labelled as visitor stars, their average with one decimal place and the number of ratings behind it.
Every answer that gives a recipe, in a list or alone, has both.
Without any visitor rating there is no average and the number is 0.
Recipe cards do not show them.

### Recipes can be sorted by visitor stars

Every sort menu of recipes offers Visitor stars, to members and visitors.
The recipes that the most visitor ratings were given to come first, among equally many the higher average, and recipes without any come last.
Reversing the direction reverses this, unrated recipes included.

### Visitor stars stay with their recipe

They are kept while the recipe is not public, when members still see them and visitors see nothing of the recipe.
... [3996 more characters]
````
<details><summary>result (error), 3725 chars</summary>

````
Exit code 2
 .../product/cooking/public-access/exploring-public-groups.md |  3 ++-
 .../product/cooking/public-access/visitors-in-the-web-app.md |  3 ++-
 .../cooking/recipes/comments-ratings-sharing/general.md      | 12 ++++++------
 .../product/cooking/recipes/recipe-basics/recipe-page.md     |  3 ++-
 .../cooking/recipes/recipe-basics/search-and-suggestions.md  |  2 +-
 5 files changed, 13 insertions(+), 10 deletions(-)
 M docs/spec/product/cooking/public-access/exploring-public-groups.md
 M docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
 M docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
 M docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 M docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
?? docs/spec/open.md
?? docs/spec/product/cooking/recipes/comments-ratings-sharing/visitor-stars.md
 7550 docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md
10841 docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
10608 docs/spec/product/cooking/recipes/recipe-basics/recipe-page.md
 7582 docs/spec/product/cooking/recipes/recipe-basics/search-and-suggestions.md
10418 docs/spec/product/cooking/public-access/exploring-public-groups.md
46999 total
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
- Write comments that document what the code does only when
... [1225 more characters]
````
</details>

**15. Bash** 
````
git diff && git add docs/spec && git commit -q -F - <<'EOF'
docs: add visitor stars to the spec

Visitors without an account can give stars to public recipes.
The spec keeps these stars apart from the ratings of members.
open.md asks the owner about a goal that conflicts with this feature.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 7826 chars</summary>

````
diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-public-groups.md
index 4f4e955..64880d0 100644
--- a/docs/spec/product/cooking/public-access/exploring-public-groups.md
+++ b/docs/spec/product/cooking/public-access/exploring-public-groups.md
@@ -29,7 +29,8 @@ Why: They are shared by all households of a group, so household privacy does not
 
 ### Explore a public group
 
-Read-only addresses under /api/explore/groups/{group} that need no sign-in.
+Addresses under /api/explore/groups/{group} that need no sign-in.
+They only read, except for [visitor stars](../recipes/comments-ratings-sharing/visitor-stars.md#visitors-give-stars-to-public-recipes).
 
 #### A private or unknown group cannot be explored
 
diff --git a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
index 56f72f7..7ba3772 100644
--- a/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
+++ b/docs/spec/product/cooking/public-access/visitors-in-the-web-app.md
@@ -59,6 +59,7 @@ The choices in a visitor's filters for categories, tags, tools, foods, labels an
 
 Controls that need membership, such as Create, favorite, edit and the card menus, are not shown to visitors at all instead of being shown disabled.
 The star rating is the exception: it stays visible but cannot be changed.
+Apart from it, the recipe page offers [visitor stars](../recipes/comments-ratings-sharing/visitor-stars.md#visitors-give-stars-to-public-recipes).
 
 Why: A recipe card's menu would hold no items for someone who is not signed in, so it is hidden.
 
@@ -135,7 +136,7 @@ Addresses with the older separate parameters for categories, tags, tools, foods
 #### Newest recipes first by default
 
 The recipe page sorts by creation date, newest first, until something else is chosen.
-It offers name, created, last made (members only), rating, total time, updated and random; the direction is switched separately and kept when the field changes.
+It offers name, created, last made (members only), rating, [visitor stars](../recipes/comments-ratings-sharing/visitor-stars.md#recipes-can-be-sorted-by-visitor-stars), total time, updated and random; the direction is switched separately and kept when the field changes.
 
 #### Reset clears search, filters and sort
 
diff --git a/docs/spec/product/cooking/recipes/comments-ratings-sharing/general.md b/docs/spec/pro
... [5326 more characters]
````
</details>

I wrote visitor stars into the spec and committed it on this branch with `Code: none (follows)`. **Please answer the question in `docs/spec/open.md` before the code is built.** Your request goes against the existing goal "I want nobody unknown to be able to leave anything on it". CI stays red until that file is answered and removed.

The main entry is `docs/spec/product/cooking/recipes/comments-ratings-sharing/visitor-stars.md`. These points are my choices, not part of your request:

1. **Visitor stars are counted apart from the members' ratings:** they never change a recipe's rating, or sorting and filtering by rating.
2. **One rating for each recipe from one network address:** a household counts once, a later rating replaces the earlier one, and it can't be taken back. People can cheat by changing connections, and on some server setups by faking the address.
3. **Visitors give stars to public recipes:** one to five whole stars, only when signed out in the app, on every public recipe with no off switch. The API doesn't check for sign-in.
4. **Members and visitors see how popular a recipe is:** average and number of ratings on the recipe page and in API answers, but not on recipe cards.
5. **Recipes can be sorted by visitor stars:** the number of ratings ranks first, then the average, so this measures popularity more than quality.
6. **Nothing about the visitor can be read back:** the address is stored only scrambled, nothing is kept in the browser, and a reload doesn't show the visitor's own stars.
7. **Visitor stars stay with their recipe:** they are kept while it is private, deleted with it and not copied.
8. **Existing entries:** I added the exception to those that said visitors can't rate, that Explore is read-only, or that ratings need a sign-in.

No decisions changed.
