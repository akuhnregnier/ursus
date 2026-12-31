# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -5
````
<details><summary>result, 9118 chars</summary>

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
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- **Appendix:** every file may end with `## Appendix`, for what would interrupt the reading further up: long tables, complete lists, formats, calculations, examples. Each
... [6618 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md product/cooking/general.md product/cooking/public-access/*.md product/cooking/recipes/general.md product/cooking/recipes/comments-ratings-sharing/{general,ratings-and-favourites}.md; cat glossary.md open.md 2>/dev/null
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

**3. Bash** 
````
cd /work/shelfie/docs/spec && grep -rn '^## Goals' -A8 product | grep -v '## '; echo ---; grep -rniE 'favou?rite|rating|popular|visitor|anonymous|without an account|not signed in|signed.out' . --include=*.md | grep -vE 'public-access/|ratings-and-favourites.md' | cut -c1-260
````
<details><summary>result, 1914 chars</summary>

````
<persisted-output>
Output too large (71.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/f3d65314-fba4-4e4f-8d0f-2ecc188a5810/tool-results/bmwokdjzm.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md-4-
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md-5-As a cook I want to label a recipe with my own words while I am writing it down, so that I can find it again the way I think about it.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md-6-
[… 69.6KB omitted …]
./product/accounts/users/sign-in-and-sessions.md:176:Why: Without a way around it, a person who just signed out or whose external sign-in failed would be sent straight back into it.
./product/accounts/users/sign-in-and-sessions.md:230:#### Signed-out visitors are sent to login and back
./product/accounts/users/sign-in-and-sessions.md:232:Opening a page of this area that needs an account, such as the profile pages or the member list, while signed out leads to the login page, and after signing in to the page that was asked for.
./product/accounts/users/sign-in-and-sessions.md:256:When the session cookie is removed in one tab, other open tabs of the app also treat the person as signed out, and a renewed token is taken over by them.
./product/general.md:265:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
./technical/queries.md:7:Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.
./technical/queries.md:11:### Public visibility is a condition apart from the visitor's query
./technical/queries.md:16:Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/shelfie/docs/spec/product && cat cooking/recipes/comments-ratings-sharing/{general,ratings-and-favourites}.md
````
<details><summary>result, 14319 chars</summary>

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
... [11819 more characters]
````
</details>

**5. Bash** 
````
cat cooking/public-access/{general,visitors-in-the-web-app}.md
````
<details><summary>result, 12946 chars</summary>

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
# Visitors in the web app

## Goals

As a guest I want to see only the things I can actually do, so that I am not puzzled by buttons mean
... [10446 more characters]
````
</details>

**6. Bash** 
````
cat cooking/public-access/{exploring-public-groups,group-settings,shared-recipes-and-media}.md | head -250; cat cooking/general.md | grep -n '^##' 
````
<details><summary>result, 14307 chars</summary>

````
# Public groups

## Goals

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

## Rules

### Public lists come in pages of at most 100

Every public listing added from now on returns at most 100 entries per page; perPage above 100 or -1 is refused with 422.
A single crawler that asks for everything at once slows the server for the whole family.

### Organizers, foods and labels are public with their group

Categories, tags, tools, foods and labels belong to the group, not to a household: in a public group visitors see all of them, whatever the privacy of households and recipes.

Why: They are shared by all households of a group, so household privacy does not apply to them.

### Explore a public group

Read-only addresses under /api/explore/groups/{group} that need no sign-in.

#### A private or unknown group cannot be explored

Every explore address takes the group by slug or id.
For a group that is private or does not exist the answer is 404.

#### Visitors see the public households

A visitor lists the households of a public group that are not private, and reads one by its slug.
A private household is not listed and answers 404.

#### Visitors see the public recipes of all public households

A visitor lists, searches and filters the publicly visible recipes of all households of the group together, and reads one by its slug.
Any other recipe is left out of lists and answers 404.

#### Suggestions for visitors use only public recipes

A visitor who names foods and tools gets recipe suggestions from the 
... [11807 more characters]
````
</details>

**7. Bash** 
````
cd /work/shelfie/docs/spec && sed -n '/rate limit\|too many\|429/Ip' product/general.md product/accounts/general.md product/accounts/users/*.md technical/*.md | cut -c1-200 | head -30; cat technical/queries.md; grep -n '^###' technical/stored-data.md technical/database.md technical/web-app.md; wc -c product/cooking/recipes/comments-ratings-sharing/* product/cooking/public-access/* product/general.md
````
<details><summary>result, 1984 chars</summary>

````
# Looking up and listing

## Decisions

### Additions are looked up across households

Writing a comment or timeline event, rating a recipe and making a share link look the recipe up in the whole group, not only in the household of the user.

Why: Recipes are visible to the whole group, so a household-only lookup would reject valid requests about recipes of other households.

### Public visibility is a condition apart from the visitor's query

Every public listing applies the visibility rules as its own condition on the data.
They are never added to the query filter text of the request.

Why: Quotes or brackets in the visitor's filter text can swallow whatever is appended to it.
technical/stored-data.md:5:### A day of cooking counts as its end
technical/stored-data.md:11:### The household of an entry is not stored on it
technical/stored-data.md:17:### Generated subjects are stored as text keys
technical/database.md:5:### Database changes come with migrations for both databases
technical/web-app.md:5:### Household preferences are fetched again on entry
technical/web-app.md:11:### The tab opens before share links are made
technical/web-app.md:17:### Randomize adds the new meal before it removes the old one
technical/web-app.md:21:### Recipe filtering has one list of fields
 5613 product/cooking/recipes/comments-ratings-sharing/comments.md
 7311 product/cooking/recipes/comments-ratings-sharing/general.md
 7009 product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
 8413 product/cooking/recipes/comments-ratings-sharing/share-links.md
11480 product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
10292 product/cooking/public-access/exploring-public-groups.md
 2363 product/cooking/public-access/general.md
 6204 product/cooking/public-access/group-settings.md
10439 product/cooking/public-access/shared-recipes-and-media.md
10584 product/cooking/public-access/visitors-in-the-web-app.md
16908 product/general.md
96616 total
````
</details>

**8. Bash** 
````
cd /work/shelfie/docs/spec/product && sed -n 60,420p general.md
````
<details><summary>result, 13867 chars</summary>

````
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

In every required name or text added from now on, surrounding whitespace is removed before saving, and what is then empty is refused with 422.
Blank entries looked like a fault and could hardly be tapped to remove them.

#### 
... [11367 more characters]
````
</details>

**9. Bash** 
````
cat cooking/general.md; cat cooking/recipes/general.md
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

**10. Bash** 
````
cd /work/shelfie/docs/spec && grep -rh '^## Goals' -A30 product | grep '^As ' | grep -iE 'visitor|stranger|public|popular|star|private|without an account|server|trust|guest'; grep -rn -iE 'rating|share link' product/cooking/public-access/shared-recipes-and-media.md product/cooking/recipes/recipe-basics/{recipe-page,search-and-suggestions}.md | cut -c1-200; grep -rniE '429|rate.limit|too many (attempts|requests)|locked' . | cut -c1-200 | head
````
<details><summary>result, 15042 chars</summary>

````
As a cook with a public side I want to show a chosen collection to the world while keeping private dishes out of it, so that I can share my cooking without exposing everything.
As a guest I want to look through a themed selection that a family has opened to others, so that I find something to cook without being one of them.
As a cook I want to correct or remove a note I made by mistake, so that the story of a recipe can be trusted.
As a parent with a private collection I want to let one outsider see one dish and nothing more, so that the rest of our family's cooking stays ours.
As a guest I want to save a copy of the recipe I was sent, so that I still have it after my access has ended.
As a grandparent receiving a recipe from my family I want it to open as a clear page with no sign-up, so that I can simply start cooking.
As a parent I want the stars to speak only for people who have eaten at our table, so that I can trust them when I plan a birthday.
As a cook I want to show one recipe to somebody without an account, so that they can cook it too.
As a guest I want to get the dish I enjoyed at a friend's table without having to join anything, so that I can make it for my own family.
As a host with more guests than planned, I want the amounts to follow the number at the table, so that there is enough without my doing sums.
As a home cook who was interrupted while choosing, I want to come back to where I was looking, so that I don't have to start the hunt again.
As a guest who opens a file attached to somebody's recipe, I want it to be unable to run anything in my browser, so that looking at it is safe.
As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.
As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.
As an administrator helping relatives move in, I want an oversized or tampered archive to be unable to harm the server, so that everybody else can go on using it.
As a cook whose favourite site turns automated visitors away, I want another way to hand over what I see on the page, so that I can still keep the recipe.
As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.
As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

... [12542 more characters]
````
</details>

**11. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -rn -B25 -A30 'nobody unknown to be able to leave' . 
````
<details><summary>result, 4090 chars</summary>

````
./accounts/administration/backups-and-maintenance.md-1-# Backups and maintenance
./accounts/administration/backups-and-maintenance.md-2-
./accounts/administration/backups-and-maintenance.md-3-## Goals
./accounts/administration/backups-and-maintenance.md-4-
./accounts/administration/backups-and-maintenance.md-5-As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.
./accounts/administration/backups-and-maintenance.md-6-
./accounts/administration/backups-and-maintenance.md:7:As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.
./accounts/administration/backups-and-maintenance.md-8-
./accounts/administration/backups-and-maintenance.md-9-As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.
./accounts/administration/backups-and-maintenance.md-10-
./accounts/administration/backups-and-maintenance.md-11-As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.
./accounts/administration/backups-and-maintenance.md-12-
./accounts/administration/backups-and-maintenance.md-13-As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.
./accounts/administration/backups-and-maintenance.md-14-
./accounts/administration/backups-and-maintenance.md-15-As an administrator I want to find out whether the product can send mail, so that I learn of a problem before a relative waits for a message that never comes.
./accounts/administration/backups-and-maintenance.md-16-
./accounts/administration/backups-and-maintenance.md-17-As somebody who has run into a fault I want to describe my installation to those who can help without giving away private details, so that I get an answer without exposing my family.
./accounts/administration/backups-and-maintenance.md-18-
./accounts/administration/backups-and-maintenance.md-19-## Rules
./accounts/administration/backups-and-maintenance.md-20-
./accounts/administration/backups-and-maintenance.md-21-### New files for download are named by their time
./accounts/administration/backups-and-maintenance.md-22-
./accounts/administration/backups-and-maintenance.md-23-The
... [1590 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec && cat > /tmp/edit.py <<'EOF'
import pathlib
def sub(f, old, new):
    p = pathlib.Path(f); t = p.read_text()
    assert t.count(old) == 1, (f, old, t.count(old))
    p.write_text(t.replace(old, new))
C = 'product/cooking/recipes/comments-ratings-sharing/'
R = C + 'ratings-and-favourites.md'
G = C + 'general.md'
L = 'ratings-and-favourites.md#visitors-stars'

sub(R, "## Rules\n", "As a cook I want to see which of our public recipes people outside the family like, so that we know what is popular.\n\n## Rules\n")
sub(R, "Writing the recipe's rating directly does not change it.\n", "Writing the recipe's rating directly does not change it.\n[Visitors' stars](#visitors-stars) don't count.\n")
p = pathlib.Path(R)
p.write_text(p.read_text().rstrip('\n') + """

### Visitors' stars

Stars that people without an account give to public recipes, so that the group sees what is popular.

#### A visitor gives a public recipe one to five stars

Without signing in, anyone can give a [publicly visible recipe](../../public-access/general.md#public-visibility-what-an-anonymous-visitor-may-see) one to five whole stars, on its recipe page or through the public addresses.
For any other recipe the answer is 404, and any other value is refused with 422.
The page of a share link offers no stars.
A signed-in user is offered none either, also in another group.

#### A visitor's stars count once per browser

A browser has at most one visitor rating for a recipe, and it can change it or take it back.
No name, account or e-mail address is asked for, and nothing kept with the stars says who gave them.
Somebody who clears the browser's data or uses another one counts again.

#### One address gives at most 100 visitor ratings a day

From one internet address at most 100 new visitor ratings are taken within 24 hours; more are refused with 429 and a sentence in detail.message.
Changing or taking back one that stands is not a new one.

Why: Without an account nothing else stops a script from making a recipe look popular.

#### Visitors' stars are kept apart from the family's

They never change the recipe's [rating](#a-recipes-rating-is-the-average-of-its-users-ratings), anyone's own rating, or what sorting and filtering by rating find.

Why: The family's stars speak only for its own people.

#### Members see how popular a recipe is with visitors

A member of the group sees on the recipe page the average of its visitor stars and how many visitor ratings it has.
Visitors see only the stars they gave themselves, not these totals.

#### Members can sort recipes by visitor stars

The recipe list's sort menu offers members of the group Visitor stars: the recipes with the most visitor ratings come first, among equals the higher average.
The public recipe list and suggestions refuse to sort or filter by visitor stars with 400.

#### Visitors' stars stay while a recipe is not public

When a recipe stops being publicly visible, its visitor stars are kept and members
... [3704 more characters]
````
<details><summary>result, 814 chars</summary>

````
 .../public-access/exploring-public-groups.md       |  2 +-
 .../public-access/visitors-in-the-web-app.md       |  7 ++--
 .../recipes/comments-ratings-sharing/general.md    | 12 +++---
 .../ratings-and-favourites.md                      | 47 ++++++++++++++++++++++
 .../cooking/recipes/recipe-basics/recipe-page.md   |  2 +-
 .../recipe-basics/search-and-suggestions.md        |  2 +-
 6 files changed, 60 insertions(+), 12 deletions(-)
 5613 product/cooking/recipes/comments-ratings-sharing/comments.md
 7604 product/cooking/recipes/comments-ratings-sharing/general.md
 9450 product/cooking/recipes/comments-ratings-sharing/ratings-and-favourites.md
 8413 product/cooking/recipes/comments-ratings-sharing/share-links.md
11480 product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
42560 total
````
</details>

**13. Bash** 
````
cd /work/shelfie && sed -n '/Writing Style/,+30p' CONTRIBUTING.md; git diff; git branch --show-current
````
<details><summary>result, 14320 chars</summary>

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

diff --git a/docs/spec/product/cooking/public-access/exploring-public-groups.md b/docs/spec/product/cooking/public-access/exploring-publ
... [11820 more characters]
````
</details>

**14. Bash** 
````
git add -A docs/spec && git commit -q -F - <<'EOF'
docs: specify visitor stars for public recipes

Add rules for stars that a person without an account gives to a public
recipe. These stars do not change the rating of the group.

docs/spec/open.md has one question for the owner. A goal says that nobody
unknown can leave anything on the installation.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 68 chars</summary>

````
a3be080 docs: specify visitor stars for public recipes
bce0e19 Start
````
</details>

I wrote visitor stars into the spec and committed it on branch `change` with `Code: none (follows)`. No code has changed.

**Please answer `docs/spec/open.md` before the code is built.** Your goal under backups and maintenance says nobody unknown can leave anything on the installation, and visitor stars break that. Should every public recipe take stars, only installations that switch it on, or none? The rules currently say every public recipe. CI stays red while that file exists.

What the spec now says that you didn't ask for, most consequential first:

1. **Visitors' stars are kept apart from the family's:** they never change the family's rating, so it still speaks only for people at your table.
2. **Members see how popular a recipe is with visitors:** average and number of ratings on the recipe page; visitors see only their own stars.
3. **A visitor's stars count once per browser:** no name or e-mail is asked for, and clearing the browser lets someone count again.
4. **One address gives at most 100 visitor ratings a day:** I picked the number. People sharing one internet address share the limit.
5. **A visitor gives a public recipe one to five stars:** whole stars only; none on share link pages or for signed-in users, including other groups' members.
6. **Members can sort recipes by visitor stars:** the most ratings come first, then the higher average.
7. **Visitors' stars stay while a recipe is not public:** they can't be changed until it is public again; deleting the recipe removes them, and copies start without.

No decisions changed. I also added your "see what is popular" as a goal in the stars and hearts file.
