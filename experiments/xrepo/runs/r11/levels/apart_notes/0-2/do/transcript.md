# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && ls docs/spec && cat docs/spec/README.md && wc -c docs/spec/*.md docs/spec/**/*.md
````
<details><summary>result, 6396 chars</summary>

````
On branch change
nothing to commit, working tree clean
b00d0c6 Start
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
... [3896 more characters]
````
</details>

**2. Bash** 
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

**3. Bash** 
````
for f in stories/*.md technical/*.md; do echo "=== $f"; cat $f; done; ls -R; ls ../../.github/workflows; grep -rn "spec" ../../.github/workflows | head
````
<details><summary>result, 9275 chars</summary>

````
=== stories/general.md
# Stories: the whole product

## Goals

### All of it

A family wants its recipes, meal plans and shopping lists in one place that it hosts itself, so that looking after its meals is pleasant for everybody in it.

As a parent sharing one installation with relatives and friends I want each family's and each kitchen's affairs to stay with those they belong to, so that we can use it together without living in each other's business.

As somebody cooking and shopping with patchy reception and a busy head I want the product to tell me plainly what happened and not do things twice or by halves, so that I don't have to check its work.
=== technical/ai-imports.md
# AI imports

## Decisions

### AI recipes are built by one step-wise workflow that only drafts

Every recipe that AI builds from text, images, documents or pages goes through one workflow: transcribe the sources faithfully, build the recipe from that transcript, then translate, enrich the steps and resolve organizers, each as a request of its own.
The workflow never saves: its caller does.
Video addresses that are scraped outside the AI import have their own path.

Why: One job per request keeps small models usable.
=== technical/code.md
# Code and tests

## Decisions

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### The permission of every route is listed in one test

Which routes need which permission is declared and listed in one test, so that a change of who may call a route is deliberate.
=== technical/database.md
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
=== technical/outgoing-requests.md
# Requests and messages sent out

## Decisions

### A message is never sent with an empty body

An empty message body is replaced before sending with the word generic.

Why: The notification library does not send a message without a body.

### A blocked action target is reported before the answer

The address of a post action is checked while the trigger request is handled, and only then is sending left to the background.

Why: A target blocked in the background would be dropped without the person ever seeing it.

### The checked address is the one connected to

The request goes only to th
... [6775 more characters]
````
</details>

**4. Bash** 
````
for f in stories/*/*.md stories/*/*/*.md; do echo "=== $f"; cat $f; done
````
<details><summary>result, 2041 chars</summary>

````
<persisted-output>
Output too large (48.3KB). Full output saved to: /root/.claude/projects/-work-shelfie/322e6a74-3ca2-44a6-97d8-75b1f37ad0d7/tool-results/bj001p80p.txt

Preview (start and end):
=== stories/accounts/administration.md
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

[… 46.6KB omitted …]
As a home cook who was interrupted while choosing, I want to come back to where I was looking, so that I don't have to start the hunt again.

As a cook without an oven or blender to hand, I want suggestions that fit the equipment I have, so that I don't get stuck halfway.

### Writing and deleting recipes

As a home cook, I want to correct and improve a recipe as I learn, so that it turns out better the next time.

As a grandparent handing over the running of the family table, I want to pass my recipes to somebody else, so that they can be looked after when I no longer do it.

As a cook who wants to experiment, I want to try changes on a copy, so that the version my family loves stays safe.

As a parent who makes one sauce for several dishes, I want those dishes to build on the sauce's own recipe, so that I don't write it out again and again.

As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mistake.

As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.

As a cook I want the dishes we make only once every few years, for a wedding or a christening, to be there when the day comes, so that the tradition goes on.

As a cook who has spoilt a recipe by changing it I want to go back to how it was last week, so that a bad idea can be undone.
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/stories && cat accounts/*.md
````
<details><summary>result, 10981 chars</summary>

````
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

As somebody who helps relatives with their installation I want its running kept in the hands of those trusted with it, so that a curious family member can't change things for every household by accident.

### AI and first-time setup

As somebody setting up the product for my family for the first time I want to be led through the essentials, so that we can start cooking without my having to study how it all works.

As an administrator I want to connect the AI service of my choice for a group, so that its members get help with their recipes from a provider I trust.

As the person paying for the AI service I want my access to it kept from prying eyes, so that nobody runs up costs in my name.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to see what takes up room and clear out leftovers, so that the family doesn't run out of space.

As an administrator I want to find out whether the produc
... [8481 more characters]
````
</details>

**6. Bash** 
````
cat cooking/foods-units-labels.md cooking/general.md cooking/households.md cooking/meal-plan.md
````
<details><summary>result, 12050 chars</summary>

````
# Stories: foods units labels

## Goals

### All of it

As a cook I want ingredients to be known as foods and units, so that scaled recipes and shopping lists add up amounts sensibly.

As a shopper I want the things we buy to be known and sorted the same way for everyone at home, so that lists are easy to read whoever filled them.

As somebody who cooks in another language I want the names of ingredients and measures to be the ones we use, so that the whole family understands recipes and lists.

### Data pages and pickers

As a keeper of our recipe collection I want to look over all our ingredients and tidy many at once, so that housekeeping doesn't take a whole evening.

As a cook writing down a recipe I want to add a missing ingredient as I go, so that I don't lose my place.

As a clumsy typist I want the right ingredient offered even when I misspell it, so that I pick it instead of making another.

As a careful organizer I want to be warned what a deletion would affect, so that I don't leave holes in recipes people rely on.

As a guest cook used to other measures I want to read amounts in the units I know, so that I can follow the family's recipes without converting them.

As a shopper I want to note what we have in the cupboard, so that it is taken into account when I plan what to buy and cook.

### Matching and measures

As a cook pasting in a recipe I want its ingredients recognised as ones we already have, so that I don't end up with near copies.

As somebody who calls a thing by another name I want my word for it to be understood, so that I can write the way I speak.

As a shopper I want amounts given in related measures to be combined, so that I see one total to buy.

As a parent jotting down something specific I want my words kept unless they clearly mean a known ingredient, so that I don't come home with the wrong thing.

As somebody moving recipes over from another server I want only true equivalents to be joined, so that different ingredients aren't blurred into one.

As a shopper typing in a hurry I want new items to land in the right part of the shop by themselves, so that I don't have to sort them.

### Merging and seeding

As a household setting up for the first time I want to start with common ingredients and measures already there, so that we can cook instead of typing word lists.

As a family that writes in its own language I want the ready-made words in that language, so that nobody has to rename them one by one.

As an organizer I wan
... [9550 more characters]
````
</details>

**7. Bash** 
````
cat cooking/public-access.md cooking/shopping-lists.md
````

**8. Bash** 
````
cat cooking/recipes/[cg]*.md
````
<details><summary>result, 7525 chars</summary>

````
# Stories: public access

## Goals

### All of it

As a group we want to decide what people without an account can see, so that we can show recipes to others and keep the rest to ourselves.

As a cook who has changed my mind about sharing I want taking something back to count straight away, so that people can't go on reading what I now keep private.

As a relative from another family's group I want to enjoy what this family has opened to others without being able to disturb it, so that being signed in elsewhere gives neither of us a surprise.

### Public groups

As a friend of the family without an account I want to look through the recipes they have opened to others, so that I can cook the dish I enjoyed at their table.

As a guest with a half-empty fridge I want to name what I have and get suggestions from a public collection, so that I can cook something without going shopping.

As a visitor looking for tonight's dinner I want to narrow a large public collection by what it is, what goes into it and what I need to make it, so that I find something that suits me quickly.

As a neighbour I want to browse the themed collections a family has made public, so that I can find a whole set of ideas for an occasion.

As somebody who builds a community website I want to fetch a group's public recipes piece by piece without signing in, so that I can show them there without holding anybody's password.

As a parent in a household that keeps to itself I want strangers browsing our group to find nothing of ours that we haven't opened, so that sharing by others doesn't expose us.

### Group settings

As the person who looks after our family's group I want one switch that closes everything to outsiders, so that I can be sure of our privacy without checking every recipe.

As a parent who closed the group for a while I want what we had chosen to share to come back when we open it again, so that I don't have to set it all up a second time.

As somebody new to the family's group I want to see who else is in it and which households there are, so that I know whose cooking I am looking at.

As an ordinary member I want to know that only those trusted with the group can change what it shows to the world, so that nobody opens our kitchen on a whim.

As an administrator of a small home server I want to find out how much room our recipes take up, so that I can act before the disk fills.

As a grandparent who finds announcements distracting I want our group to be able to switch them 
... [5025 more characters]
````
</details>
<details><summary>result, 8648 chars</summary>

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
... [6148 more characters]
````
</details>

**9. Bash** 
````
cat cooking/recipes/importing.md cooking/recipes/recipe-basics.md
````
<details><summary>result, 9728 chars</summary>

````
# Stories: importing

## Goals

### All of it

As a home cook I want to bring in a recipe from a web page, a picture or a text, so that I don't have to type it.

As somebody coming from another recipe app I want to take my recipes along, so that I don't start over.

As somebody who saves recipes from strangers' websites and files, I want bringing them in to be safe for our home network and our own recipes, so that a bad source can't do harm.

As somebody new to a household, I want what I bring in to count as mine and to be shown only as openly as our household chooses, so that I don't publish anything by accident.

As a home cook on a patchy connection, I want a try that goes wrong to leave what I gave it in place, so that I can simply try again without gathering it all a second time.

As a parent adding recipes between other chores, I want to see whether an import is still working, has finished or has failed, so that I don't wait for nothing or start it twice.

### AI imports

As a grandchild, I want to turn a photo of my grandmother's handwritten card into a recipe, so that her dish survives after the card has faded.

As a teenager who learns from cooking videos, I want the dish in a video written down as ingredients and steps, so that I can cook it without pausing and rewinding.

As a home cook with a recipe in a language I struggle with, I want to get it in one that I read well, so that I can follow it without looking up words at the stove.

As an administrator paying for an AI service, I want its secret key to stay hidden once I have entered it, so that nobody can copy it and run up my bill.

As the person who looks after our family's group, I want to tell the AI how we like our recipes written, so that new ones suit us without being rewritten by hand.

As a cook with a recipe scattered over a web page, a scanned leaflet and my own scribbled changes, I want them combined into one, so that my changes are not lost beside the original.

### Reading ingredient lines

As a shopper, I want the amounts and foods in a recipe understood as such, so that what I need to buy can be worked out from it.

As a cook who doesn't trust guesses, I want to check the doubtful readings against what the recipe said, so that a wrong amount doesn't spoil the meal.

As somebody who cooks from recipes in another language than English, I want a way of reading ingredient lines that copes with mine, so that I don't have to correct nearly every one.

As the one who keeps our kitche
... [7228 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/product && grep -rniE "offline|connection|reception|comment.*(hide|hidden|off|disabl)|hid(e|den) .*comment|disable comments|print|password.*(reset|forgot)|reset.*(mail|link)|calendar|convert|cups|one household|exactly one|another household|private|hidden|owner|read aloud|price|cost|assign|within (a|one|two) second|quick|fast" . | cut -c1-260
````
<details><summary>result, 2089 chars</summary>

````
<persisted-output>
Output too large (48.5KB). Full output saved to: /root/.claude/projects/-work-shelfie/322e6a74-3ca2-44a6-97d8-75b1f37ad0d7/tool-results/bbb2tqka5.txt

Preview (start and end):
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:71:Under /api/explore/groups/{group}/organizers anyone can list and open the categories, tags and tools of a group that is not private, whether or not a public recipe uses them.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:72:For a private group the answer is 404.
./cooking/recipes/cookbooks-organizers/categories-tags-tools.md:125:#### Merging tools drops the source's owners
[… 46.7KB omitted …]
./accounts/users/general.md:30:Asking for a reset link matches the email address the same way.
./accounts/users/general.md:35:Registration, password reset, creation of an account by an administrator and the command line password change set no minimum length on the server.
./accounts/users/general.md:59:A token pasted into a script must not be enough to lock its owner out.
./general.md:12:The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
./general.md:167:Bad reception in shops doubled amounts.
./general.md:255:#### Moving to another household takes nothing away
./general.md:257:Every further way of moving a user to another household of the same group leaves their comments, timeline events, ratings, favourite marks and share links as they were.
./general.md:268:A typo in the sign-up form cost people their only invitation.
./general.md:270:#### Permissions don't move to another household
./general.md:272:Every new way of moving a user to another household clears canManageHousehold, canManage, canInvite and canOrganize, unless the same request by an administrator sets them.
./general.md:298:A clean-up that leaves broken pictures costs more than the space it frees.
./general.md:300:#### A failure in one household does not stop a task for the others
./general.md:310:#### Uploaded photos lose their hidden data
</persisted-output>
````
</details>

Checking the existing rules for each note, so I don't add a goal that's already there or that contradicts a rule.


**11. Bash** 
````
grep -rniE "offline|no connection|without a connection|loses (the |its )?connection" . | cut -c1-500; echo ---CAL; grep -rniE "calendar" cooking/meal-plan | cut -c1-300; echo ---HH; grep -rniE "one household|belongs to|exactly one|a user (is|has) " . | cut -c1-300; echo ---VIS; grep -rniE "see the recipe|visible to|recipe.*(private|hidden)|hidden from" . | cut -c1-300
````
<details><summary>result, 15500 chars</summary>

````
./cooking/shopping-lists/web-app-pages.md:258:### Staying in step with the server and working offline
./cooking/shopping-lists/web-app-pages.md:280:#### Offline banner and limits
./cooking/shopping-lists/web-app-pages.md:282:Offline, a banner says items can still be added, changed and removed and will sync once back online.
./accounts/users/sign-in-and-sessions.md:233:A background renewal that fails for another reason than 401, such as being offline, is tried again after 1, 2, 3, 4 and 5 minutes and then left until the person returns to the window or the connection comes back.
---CAL
cooking/meal-plan/feed-webhooks-and-history.md:7:#### The calendar feed shows the plan
cooking/meal-plan/feed-webhooks-and-history.md:9:GET /api/households/mealplans/ical/{token} needs no login and returns the household's plan as an iCal calendar: day and week entries dated within the last 90 days or later.
cooking/meal-plan/feed-webhooks-and-history.md:35:### Calendar feed in detail
cooking/meal-plan/feed-webhooks-and-history.md:37:The secret feed address returns an iCalendar file whose content and look are set by query parameters.
cooking/meal-plan/feed-webhooks-and-history.md:39:#### The feed is a calendar named after the household
cooking/meal-plan/feed-webhooks-and-history.md:41:The feed is served as text/calendar with the file name mealplan.ics and no-cache, named "Mealie - <household>".
cooking/meal-plan/feed-webhooks-and-history.md:42:It suggests that calendar apps refresh it every hour.
cooking/meal-plan/feed-webhooks-and-history.md:60:tz takes an IANA time zone name for the start times and is announced in the calendar; without it the server's zone is used.
cooking/meal-plan/feed-webhooks-and-history.md:81:#### Edits reach subscribed calendars as updates
cooking/meal-plan/feed-webhooks-and-history.md:154:### Subscribe to Calendar dialog
cooking/meal-plan/feed-webhooks-and-history.md:156:A dialog in the planner's overflow menu turns the calendar link on and off and builds the address to subscribe to.
cooking/meal-plan/feed-webhooks-and-history.md:170:#### Choosing what the calendar shows
cooking/meal-plan/general.md:21:### Plan dates are calendar days without a time zone
cooking/meal-plan/general.md:43:Removing a meal from either planner page, deleting a plan rule and turning off or resetting the calendar link take effect on the first click, with no confirmation and no undo.
cooking/meal-plan/general.md:65:The one exception is the calendar feed: whoever holds the secre
... [13000 more characters]
````
</details>

**12. Bash** 
````
grep -rniE "comment" cooking/recipes/comments-ratings-sharing/comments.md accounts/users/accounts-and-profiles.md | cut -c1-300; echo ---PRINT; grep -rniE "print" . | cut -c1-300; echo ---RESET; grep -rniE "reset" accounts/users/passwords-and-api-tokens.md | head -20| cut -c1-300;  echo ---OWN; grep -rniE "owner|convert|price|cost" cooking/recipes/recipe-basics | cut -c1-300
````
<details><summary>result, 14329 chars</summary>

````
cooking/recipes/comments-ratings-sharing/comments.md:1:# Comments
cooking/recipes/comments-ratings-sharing/comments.md:7:Under a comment there is one level and no more: whoever answers an answer is put below the comment on which the conversation started, in the order of time.
cooking/recipes/comments-ratings-sharing/comments.md:10:### Comments are left out of print
cooking/recipes/comments-ratings-sharing/comments.md:12:The comment section of a recipe page is not printed.
cooking/recipes/comments-ratings-sharing/comments.md:14:### Recipe comments
cooking/recipes/comments-ratings-sharing/comments.md:18:#### Comment: a text a user wrote on a recipe
cooking/recipes/comments-ratings-sharing/comments.md:20:A comment belongs to one recipe and one author and has a text.
cooking/recipes/comments-ratings-sharing/comments.md:23:#### Writing a comment
cooking/recipes/comments-ratings-sharing/comments.md:25:When a user comments on a recipe of the group, the comment is stored in their name and shown with the recipe.
cooking/recipes/comments-ratings-sharing/comments.md:28:#### Changing or deleting a comment
cooking/recipes/comments-ratings-sharing/comments.md:30:Changing a comment replaces its text only; recipe and author stay.
cooking/recipes/comments-ratings-sharing/comments.md:31:A deleted comment is gone.
cooking/recipes/comments-ratings-sharing/comments.md:33:#### Switching comments off hides them in the app only
cooking/recipes/comments-ratings-sharing/comments.md:35:A new recipe takes the household's setting for disabling comments.
cooking/recipes/comments-ratings-sharing/comments.md:36:Where the recipe or the viewer's household has comments disabled, the app does not show the comment section; the API still accepts and returns comments.
cooking/recipes/comments-ratings-sharing/comments.md:38:#### Comments stay on the recipe they were written on
cooking/recipes/comments-ratings-sharing/comments.md:40:A recipe duplicated, or imported from a pasted Mealie export, starts without the original's comments.
cooking/recipes/comments-ratings-sharing/comments.md:42:### Comment calls
cooking/recipes/comments-ratings-sharing/comments.md:44:Signed-in users list, read, write, change and delete comments through the API, across the group or for one recipe.
cooking/recipes/comments-ratings-sharing/comments.md:46:#### Answer to a new comment
cooking/recipes/comments-ratings-sharing/comments.md:48:A new comment is answered with 201 and the stored comment: id, recipe, text, creation 
... [11829 more characters]
````
</details>

**13. Bash** 
````
sed -n 258,300p cooking/shopping-lists/web-app-pages.md
````
<details><summary>result, 1540 chars</summary>

````
### Staying in step with the server and working offline

The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

#### Message when changes cannot be saved

When saving fails, the page says “Some changes couldn't be saved.
They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

#### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

#### The open list refreshes itself

While open, the list is reloaded every 5 seconds.
This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

#### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online.
The linked recipes and their plus and minus buttons are disabled.

#### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

#### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.
````
</details>

**14. Bash** 
````
cd /work/shelfie && cat > /tmp/g.py <<'EOF'
import pathlib
base = pathlib.Path('docs/spec/stories')

def section_end(file, heading, text):
    p = base / file
    lines = p.read_text().rstrip('\n').split('\n')
    i = lines.index(heading) + 1
    while i < len(lines) and not lines[i].startswith('#'):
        i += 1
    while lines[i-1] == '':
        i -= 1
    lines[i:i] = ['', text]
    p.write_text('\n'.join(lines) + '\n')

def replace(file, old, new):
    p = base / file
    s = p.read_text()
    assert s.count(old) == 1, old
    p.write_text(s.replace(old, new))

section_end('cooking/meal-plan.md', '### Planner pages',
    "As somebody in a household that is trying to eat less meat I want to see at a glance how many of a week's dinners are without it, so that we notice whether we are managing.")
replace('cooking/shopping-lists.md',
    "As a shopper in a shop with bad reception I want to carry on ticking things off, so that my shopping doesn't stall and nothing I did is lost.",
    "As a shopper in a shop with bad reception or none at all I want my list to go on working, so that my shopping doesn't stall and nothing I did is lost.")
section_end('cooking/shopping-lists.md', '### Lists and items',
    "As one of two who go shopping together and split up I want to know who gets what, so that we don't both fetch the same thing or both leave it behind.")
section_end('cooking/shopping-lists.md', '### Lists and items',
    "As somebody whose sister lives in another household of our group I want to see her shopping list, so that I can bring her things along.")
section_end('cooking/recipes/recipe-basics.md', '### Viewing, editing and cooking from a recipe',
    "As a cook who no longer sees well I want to have a recipe read out to me, so that I can go on cooking.")
section_end('cooking/recipes/recipe-basics.md', '### Recipe search and suggestions',
    "As somebody who has to watch the money towards the end of the month I want to know roughly what a dish costs, so that we can decide by it what to cook.")
section_end('cooking/recipes/recipe-basics.md', '### Recipe search and suggestions',
    "As a cook looking through our recipes I want the list to come up without keeping me waiting, so that choosing a dish doesn't become a chore.")
section_end('cooking/recipes/recipe-basics.md', '### Pictures, files and exports',
    "As somebody moving out I want to take the recipes I wrote into an installation of my own, so that they stay with me.")
section_end('cooking/recipes/comments-ratings-sharing.md', '### Comments',
    "As a cook who deletes a recipe of mine I want what others wrote below it to stay there to read, so that their words don't vanish through my choice.")
section_end('cooking/public-access.md', '### Visitors in the web app',
    "As a friend who opens a family's public recipe I want it on one sheet of paper without the rest of the page, so that I can have it beside me in the kitchen.")
section_end('cooking/general.md', '### All of it',
    "As 
... [657 more characters]
````
<details><summary>result, 5478 chars</summary>

````
 docs/spec/stories/accounts/users.md                           | 2 ++
 docs/spec/stories/cooking/general.md                          | 2 ++
 docs/spec/stories/cooking/meal-plan.md                        | 2 ++
 docs/spec/stories/cooking/public-access.md                    | 2 ++
 docs/spec/stories/cooking/recipes/comments-ratings-sharing.md | 2 ++
 docs/spec/stories/cooking/recipes/recipe-basics.md            | 8 ++++++++
 docs/spec/stories/cooking/shopping-lists.md                   | 6 +++++-
 7 files changed, 23 insertions(+), 1 deletion(-)
--- a/docs/spec/stories/accounts/users.md
+++ b/docs/spec/stories/accounts/users.md
+As somebody who cooks for my mother during the week and for my own family at the weekend I want to move between the two kitchens with one account, so that I don't have to keep two.
+
--- a/docs/spec/stories/cooking/general.md
+++ b/docs/spec/stories/cooking/general.md
+
+As a parent planning a birthday surprise I want my child not to come across the cake in the product before the day, so that it stays a surprise.
--- a/docs/spec/stories/cooking/meal-plan.md
+++ b/docs/spec/stories/cooking/meal-plan.md
+As somebody in a household that is trying to eat less meat I want to see at a glance how many of a week's dinners are without it, so that we notice whether we are managing.
+
--- a/docs/spec/stories/cooking/public-access.md
+++ b/docs/spec/stories/cooking/public-access.md
+
+As a friend who opens a family's public recipe I want it on one sheet of paper without the rest of the page, so that I can have it beside me in the kitchen.
--- a/docs/spec/stories/cooking/recipes/comments-ratings-sharing.md
+++ b/docs/spec/stories/cooking/recipes/comments-ratings-sharing.md
+As a cook who deletes a recipe of mine I want what others wrote below it to stay there to read, so that their words don't vanish through my choice.
+
--- a/docs/spec/stories/cooking/recipes/recipe-basics.md
+++ b/docs/spec/stories/cooking/recipes/recipe-basics.md
+As somebody moving out I want to take the recipes I wrote into an installation of my own, so that they stay with me.
+
+As a cook who no longer sees well I want to have a recipe read out to me, so that I can go on cooking.
+
+As somebody who has to watch the money towards the end of the month I want to know roughly what a dish costs, so that we can decide by it what to cook.
+
+As a cook looking through our recipes I want the list to come up without keeping me waiting, so that choosing a dish doesn't become a chore.

... [2978 more characters]
````
</details>

**15. Bash** 
````
git commit -qam "docs(spec): add goals from user notes

The notes from users give new goals. One shop goal now includes no reception.

Code: none (follows)
````
<details><summary>result, 642 chars</summary>

````
    Code: none (follows)

 docs/spec/stories/accounts/users.md                           | 2 ++
 docs/spec/stories/cooking/general.md                          | 2 ++
 docs/spec/stories/cooking/meal-plan.md                        | 2 ++
 docs/spec/stories/cooking/public-access.md                    | 2 ++
 docs/spec/stories/cooking/recipes/comments-ratings-sharing.md | 2 ++
 docs/spec/stories/cooking/recipes/recipe-basics.md            | 8 ++++++++
 docs/spec/stories/cooking/shopping-lists.md                   | 6 +++++-
 7 files changed, 23 insertions(+), 1 deletion(-)
````
</details>

I added the goals to `docs/spec/stories/` and committed them on this branch with `Code: none (follows)`. No rules, decisions or code changed.

**Before you set priorities**
- **Rules in the way:** notes 9, 15, 16 and 20 can't be fully met under today's rules, which you would have to change. Note 16 matters most, because a rule says on purpose that a deleted recipe takes everything written about it along.
- **Possible data loss (note 2):** the spec says changes made offline are silently dropped if the list on the server was updated more than 5 minutes after the device was last in step. That can easily happen while one person shops in the basement and another adds items at home.

**Each note**
1. **Meatless dinners:** new goal (meal plan).
2. **No signal:** widened the existing bad-reception goal to cover no reception at all.
3. **Reading aloud:** new goal (recipes).
4. **Newest database by March:** not added, since it's a dated task rather than a goal. Please say whether you mean PostgreSQL (the development setup uses version 15), SQLite or both.
5. **Who gets what:** new goal (shopping).
6. **Recipes to the niece:** nothing added. The goal exists, and an owner can already give a recipe to another user in the same group.
7. **Hiding the discussion:** nothing added, the goal exists. Today comments can only be switched off per household or recipe, not per person.
8. **Green button:** not added. It's a matter of looks to settle when someone works on that screen.
9. **Sister's list:** new goal. Today a list is visible only within its household.
10. **Cost of a dish:** new goal (recipes).
11. **Cups to grams:** nothing added, a goal for reading recipes in your own measures exists. I didn't check whether today's conversion turns cups of flour into grams.
12. **Taking my recipes along:** new goal for moving to your own installation.
13. **Dinners in the phone calendar:** nothing added. The goal exists, and the spec describes a calendar feed for it.
14. **German typo:** not a spec matter. German text has to be corrected in Crowdin, not in the code.
15. **Two kitchens, one account:** new goal. Today each account belongs to exactly one household.
16. **Comments surviving deletion:** new goal, against the rule above.
17. **One sheet for visitors:** new goal (public access).
18. **Forgotten password:** nothing added. The goal exists, and so does reset by mail. If this person still had to wait, check that mail is set up.
19. **Redis:** added the goal behind it, a recipe list that comes up without waiting. Whether Redis is the fix is for whoever builds it, after finding out why it's slow.
20. **Surprise cake:** new goal. Today everyone in the group can read every recipe.

Where a note gave no reason, I worded the "so that" part of the goal myself, so please check those against what your users meant.
