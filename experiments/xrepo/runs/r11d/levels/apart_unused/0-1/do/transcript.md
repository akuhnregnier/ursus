# 0-1 / do


**1. Bash** 
````
git status && git log --oneline | head -5 && cat docs/spec/README.md && ls -R docs/spec
````
<details><summary>result, 9775 chars</summary>

````
On branch change
nothing to commit, working tree clean
b3e59ba Start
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
- Then read **every goal of the whole product**: a change often goes against a need that stands in another part. They are all in `stories/`: read each file there.
... [7275 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && cat product/general.md stories/general.md product/cooking/general.md stories/cooking/general.md product/cooking/recipes/general.md stories/cooking/recipes/general.md
````
<details><summary>result, 2196 chars</summary>

````
<persisted-output>
Output too large (31.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/5a05115d-d4fb-4627-9cf4-fc14eaa600bb/tool-results/bynncc0l6.txt

Preview (start and end):
# Rules for the whole product

## Rules

### In every area

#### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

[… 29.9KB omitted …]
### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace.
People lost years of tagging with one click.

### Imports keep the group's spelling

When a new way of importing matches a category, tag or tool that the group already has, the stored name stays as it is, whatever case the source uses.
An import that turned Dessert into DESSERT had to be cleaned up by hand.
# Stories: recipes

## Goals

### All of it

As a home cook I want the recipes my family cooks in one place, so that I find them again and can cook from them.

As a parent who has spent years sorting our family's recipes, I want bringing in or tidying many of them to build on that order, so that an evening's housekeeping doesn't undo my work.

As a flatmate who shares the cooking, I want to understand why a dish we all know has changed, so that I can tell an intended change from a mistake before I cook it.

As a cook making my own version of a family dish, I want it to begin as something new, so that nobody takes it to have the past of the one it came from.
</persisted-output>
````
</details>

**3. Bash** 
````
cat product/cooking/recipes/recipe-basics/{general,writing-and-deleting,recipe-page}.md stories/cooking/recipes/recipe-basics.md; ls ../../docs/spec/open.md glossary.md 2>&1; cat glossary.md
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

### An old recipe address keeps working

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

Uploading, fetching, pasting or deleting the picture an
... [7540 more characters]
````
</details>

**4. Bash** 
````
cat stories/accounts/*.md stories/cooking/{foods-units-labels,households,meal-plan,public-access,shopping-lists}.md stories/cooking/recipes/{comments-ratings-sharing,cookbooks-organizers,importing}.md
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (42.8KB). Full output saved to: /root/.claude/projects/-work-shelfie/5a05115d-d4fb-4627-9cf4-fc14eaa600bb/tool-results/bi2u5u4oa.txt

Preview (start and end):
# Stories: administration

## Goals

### All of it

As an administrator I want to organize people into groups and households, so that they share recipes where they want to and keep the rest apart.

As an administrator I want to back up and restore the whole installation, so that no data is lost.

As an administrator I want a way back to be secured before anything sweeping changes the whole installation, so that a slip of mine doesn't cost the family its collection.

[… 40.9KB omitted …]
As somebody trying a second move after a first one went wrong, I want what is already there to stay untouched, so that my later corrections are not overwritten.

As somebody trying out a new app I want to take back a whole import in one go, so that I can start again after a mess.

As an administrator helping relatives move in, I want an oversized or tampered archive to be unable to harm the server, so that everybody else can go on using it.

### Importing web pages

As a home cook who has found a dish online, I want to keep just the recipe from the page, so that I don't have to scroll past stories and adverts while cooking.

As a teenager browsing on my phone, I want to send a page straight from the browser to our recipes, so that I don't lose it among my open tabs.

As a cook whose favourite site turns automated visitors away, I want another way to hand over what I see on the page, so that I can still keep the recipe.

As a parent looking back at a saved recipe, I want to get to the page it came from, so that I can check the original when something seems odd.

As somebody who has never added a recipe, I want to type in one that exists only in my head, so that the others at home can cook it too.

As a curious cook, I want to see what would be taken from a page before anything is saved, so that our collection doesn't fill up with broken entries.

As a bilingual family we want a recipe to keep the words it was written in, so that my grandmother can read it too.
</persisted-output>
````
</details>

**5. Bash** 
````
grep -rniE "delet|last.?made|last.?view|opened|automatic|scheduled|nightly|once a day|every day|daily" product technical | cut -c1-260
````
<details><summary>result, 2100 chars</summary>

````
<persisted-output>
Output too large (72.2KB). Full output saved to: /root/.claude/projects/-work-shelfie/5a05115d-d4fb-4627-9cf4-fc14eaa600bb/tool-results/b7d4pg5l3.txt

Preview (start and end):
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:21:Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md:43:#### Deleting an organizer keeps the recipes
[… 70.4KB omitted …]
product/general.md:90:If it hangs on what was deleted, that leaves an empty place behind or the rest moves up.
product/general.md:140:A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed.
product/general.md:171:Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids.
product/general.md:285:#### Scheduled messages are not sent late in a heap
product/general.md:287:A scheduled task added from now on that sends something to people or to their addresses drops what was due more than 60 minutes ago, for instance while the server was down.
product/general.md:290:#### Running a scheduled task twice adds nothing twice
product/general.md:292:A scheduled task added from now on that creates entries, run again for the same day, for instance after a restart, creates none a second time.
product/general.md:302:A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error.
technical/web-app.md:13:For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.
technical/web-app.md:15:Why: A browser can block a window that is opened after waiting.
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/shelfie/docs/spec/product/general.md"
}
````
<details><summary>result, 17464 chars</summary>

````
1	# Rules for the whole product
2	
3	## Rules
4	
5	### In every area
6	
7	#### Groups and households are isolated
8	
9	Groups are completely isolated from each other.
10	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
11	A request never reads or changes what is outside the requester's scope.
12	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
13	
14	#### The product runs on SQLite and on PostgreSQL
15	
16	The product runs on SQLite and on PostgreSQL.
17	
18	#### An action that finds nothing to do says so
19	
20	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
21	People took a silent 200 for done.
22	Saving an entry without a change is not an action.
23	
24	#### Names have at most 100 characters, texts at most 2000
25	
26	Names and titles that people type have at most 100 characters, longer texts at most 2000.
27	More is refused with 422, never cut off.
28	This holds for every field added from now on, also where an older field of the same kind takes more.
29	
30	#### Whoever did something is shown with id and full name
31	
32	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
33	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
34	Comments keep their older field user.
35	
36	#### The product numbers a name that is taken
37	
38	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
39	It is never refused for that and never has the same name twice.
40	A name that a person gave is taken as it is.
41	
42	#### What the product picks for removal, it shows first
43	
44	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body.
45	Without it, it answers the same as it would with it, and deletes nothing.
46	A person who names one thing and deletes it needs no confirm.
47	
48	#### What the product picks for removal is at least 14 days old
49	
50	Where the product and not a person picks what is deleted, it leaves out every
... [14964 more characters]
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
cd /work/shelfie/docs/spec/product/cooking/recipes && cat recipe-basics/general.md recipe-basics/writing-and-deleting.md
````
<details><summary>result, 14737 chars</summary>

````
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Rules

### Who may change a recipe

A recipe may be changed by its owner and by an admin.
Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
Only the owner locks or unlocks a recipe, not even an admin.
The exception is when the recipe was last made, which any user of the group records for their own household.

### Only the owner or an admin deletes a recipe

A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

### Computed servings come in halves

Servings that the product computes are rounded to the nearest half, and are at least 0.5.
Servings of 0 mean that nobody stated them, and stay 0.
The yield is not rounded this way.

### An old recipe address keeps working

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

Uploading, fetching, pasting or deleting the picture and adding a f
... [12237 more characters]
````
</details>

**9. Bash** 
````
cat comments-ratings-sharing/timeline-and-last-made.md comments-ratings-sharing/general.md; cat ../../accounts/administration/scheduled-tasks.md
````
<details><summary>result, 19127 chars</summary>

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
... [16627 more characters]
````
</details>

**10. Bash** 
````
cd /work/shelfie/docs/spec/stories && cat general.md cooking/general.md cooking/recipes/{general,recipe-basics,comments-ratings-sharing}.md
````
<details><summary>result, 11379 chars</summary>

````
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
# Stories: recipe basics

## Goals

### All of it

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

### Pi
... [8879 more characters]
````
</details>

**11. Bash** 
````
cat accounts/*.md cooking/{foods-units-labels,households,meal-plan}.md
````
<details><summary>result, 22832 chars</summary>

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

As a father I want no company to learn from us what we eat, so that nobody can tell that my daughter is ill.

As a cook whose family has its own habits I want the instructions given to the AI adapted to us, so that what it suggests fits our kitchen.

As an administrator I want to see whether an AI service really answers before anybody relies on it, so that the family doesn't discover a mistake of mine in the middle of cooking.

As somebody in a hurry to try the product I want to leave optional extras for later, so that I don't need an outside service before we can begin.

### Backups and maintenance

As a family's administrator I want to take a copy of everything away from the machine it runs on, so that a broken disk doesn't take our recipes with it.

As the one who answers for this installation I want nobody unknown to be able to leave anything on it, so that I never have to clean up after strangers.

As somebody moving the installation to a new computer I want to bring everything across as it was, so that the family carries on as if nothing had happened.

As an administrator under stress I want to be warned clearly before old data replaces what we have now, so that I don't wipe out recent work in a moment of haste.

As somebody hosting on a small computer I want to see what takes up room and clear out left
... [20332 more characters]
````
</details>

**12. Bash** 
````
cd /work/shelfie/docs/spec/stories/cooking && cat public-access.md shopping-lists.md recipes/{cookbooks-organizers,importing}.md
````
<details><summary>result, 16414 chars</summary>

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
... [13914 more characters]
````
</details>

**13. Bash** 
````
cd /work/shelfie && sed -n '/Writing Style/,+30p' CONTRIBUTING.md; wc -c docs/spec/product/general.md docs/spec/product/cooking/recipes/recipe-basics/{general,writing-and-deleting}.md docs/spec/product/accounts/administration/scheduled-tasks.md; grep -n "Appendix\|^##" docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 4563 chars</summary>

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

16317 docs/spec/product/general.md
 3637 docs/spec/product/cooking/recipes/recipe-basics/general.md
11101 docs/spec/product/cooking/reci
... [2063 more characters]
````
</details>

**14. Bash** 
````
cat > /tmp/edit.py <<'EOF'
def sub(path, old, new):
    s = open(path).read()
    assert s.count(old) == 1, (path, old)
    open(path, "w").write(s.replace(old, new))

base = "docs/spec/product/cooking/recipes/recipe-basics/"
w = base + "writing-and-deleting.md"
link = "writing-and-deleting.md#a-recipe-nobody-has-opened-for-a-year-is-deleted"

sub(w, "### Writing recipes\n", """### A recipe nobody has opened for a year is deleted

Once a day the product deletes every recipe that nobody has opened for 365 days, in all groups, without asking anybody.
It goes as in [any deletion](#deleting-recipes), with [all that people added to it](../comments-ratings-sharing/general.md#deleting-a-recipe-or-a-user-takes-their-additions-along), also when it is locked or somebody's favourite.
Each household gets at most one notification a day for this, which names all of its recipes that were deleted.

Why: The collection keeps growing.

### What counts as opening a recipe

A recipe is opened when anybody reads that one recipe: on its page, as a member, a visitor or through a share link, or by fetching it through the API.
Seeing it in a list, a search or the meal plan does not count, and neither does exporting it.

### Every recipe first has a year to be opened

The 365 days count from the latest of these: the last opening, the day the recipe was added to this installation, the update that brought this deletion, and the last restore of a backup.
The product does not know of openings before that update, and a restored backup may be older than a year.

### A recipe that is still needed stays

A recipe is not deleted for being unopened while another recipe uses it as an ingredient, or while a meal plan has it on today or a later day.

### Writing recipes
""")

sub(base + "general.md", "Anyone else gets 403.\n",
    "Anyone else gets 403.\nThe exception is [a recipe that nobody has opened for a year](%s), which the product deletes itself.\n" % link)

sub("docs/spec/product/general.md", "A person who names one thing and deletes it needs no confirm.\n",
    "A person who names one thing and deletes it needs no confirm.\nThe exception is [the daily deletion of recipes that nobody has opened](cooking/recipes/recipe-basics/%s), which runs without any call.\n" % link)

st = "docs/spec/stories/cooking/recipes/recipe-basics.md"
sub(st, "### Writing and deleting recipes\n\n", """### Writing and deleting recipes

As a home cook whose collection keeps growing I want recipes that nobody opens any more to go by themselves, so that the collection holds what we still use.

""")

open("docs/spec/open.md", "w").write("""# Open questions

## A recipe nobody has opened for a year is deleted

The new rule deletes such a recipe for good, with its pictures, files and comments, and nobody is asked first.
Today the product deletes no recipe by itself.

Two goals go against this: [dishes made only once every few years](stories/cooking/recipes/recipe-basics.md#writing-and-deleting-recipes) are t
... [768 more characters]
````
<details><summary>result (error), 673 chars</summary>

````
Exit code 2
 .../cooking/recipes/recipe-basics/general.md       |  1 +
 .../recipes/recipe-basics/writing-and-deleting.md  | 22 ++++++++++++++++++++++
 docs/spec/product/general.md                       |  1 +
 docs/spec/stories/cooking/recipes/recipe-basics.md |  2 ++
 4 files changed, 26 insertions(+)
 M docs/spec/product/cooking/recipes/recipe-basics/general.md
 M docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
 M docs/spec/product/general.md
 M docs/spec/stories/cooking/recipes/recipe-basics.md
?? docs/spec/open.md
16523 docs/spec/product/general.md
12462 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
28985 total
````
</details>

The spec text is written, and I'm now checking its links before I commit.


**15. Bash** 
````
python3 -I - <<'EOF'
import re,pathlib
def slug(h): return re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
files="open.md product/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/writing-and-deleting.md".split()
for f in files:
    p=pathlib.Path("docs/spec")/f
    for t,a in re.findall(r'\]\(([^)#]*)#([^)]+)\)',p.read_text()):
        q=p.parent/t if t else p
        ok=q.exists() and a in [slug(h) for h in re.findall(r'^#+ (.*)$',q.read_text(),re.M)]
        if not ok: print("BROKEN",f,t,a)
print("checked")
EOF
git add docs/spec && git commit -q -F - <<'EOF'
docs: specify the deletion of recipes that nobody opens

The spec now says that the product deletes a recipe that nobody opened
for 365 days. docs/spec/open.md has one question for the owner.

Code: none (follows)
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 85 chars</summary>

````
checked
faf5789 docs: specify the deletion of recipes that nobody opens
b3e59ba Start
````
</details>

I wrote the deletion into the spec and committed it with `Code: none (follows)`. No code changed.

**Please answer [`docs/spec/open.md`](docs/spec/open.md) before the code is built.** Deletion is permanent. It goes against two existing goals: rarely made dishes (weddings, christenings) should still be there when needed, and what a member who has died wrote down should stay as they left it. CI stays red while that file exists.

The main rule is "A recipe nobody has opened for a year is deleted". These are my additions beyond your request:

1. **Every recipe first has a year to be opened:** the year restarts at the update that brings this in and after a backup restore, so old recipes don't all vanish on the first night.
2. **A recipe nobody has opened…:** locked and favourite recipes go too, along with their comments, history and share links.
3. **A recipe that is still needed stays:** this covers ingredients of other recipes and meals planned for today or later.
4. **What counts as opening a recipe:** viewing it, also as a visitor, by share link or through the API. Lists, searches, the meal plan and exports don't count, and cooking from a printout isn't noticed.
5. **What the product picks for removal, it shows first:** this now has an exception, so the daily deletion runs without anybody confirming. "Only the owner or an admin deletes a recipe" has a matching exception.
6. **A recipe nobody has opened…:** each household gets at most one notification a day, naming its deleted recipes.
7. **Writing and deleting recipes (goals):** I added a goal for keeping the growing collection to what you still use.

No technical decisions changed.
