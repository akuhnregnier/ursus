# 0-2 / do


**1. Bash** 
````
git status && git log --oneline | head -15 && ls docs/spec && cat docs/spec/README.md
````
<details><summary>result, 5724 chars</summary>

````
On branch change
nothing to commit, working tree clean
a9557e6 Start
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
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows f
... [3224 more characters]
````
</details>

**2. Bash** 
````
find docs/spec -type f | xargs wc -c && for f in $(find docs/spec/product docs/spec/technical -type f | sort); do echo "=== $f"; cat $f; done; git branch -a; ls; ls mealie mealie/services mealie/services/scheduler mealie/services/scheduler/tasks
````
<details><summary>result, 2220 chars</summary>

````
<persisted-output>
Output too large (489.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/1b14cead-55ac-498a-bed9-54f505903abf/tool-results/bytyn76yp.txt

Preview (start and end):
 13306 docs/spec/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 14305 docs/spec/product/cooking/recipes/cookbooks-organizers/query-filters.md
  9903 docs/spec/product/cooking/recipes/cookbooks-organizers/cookbooks.md
  2032 docs/spec/product/cooking/recipes/cookbooks-organizers/general.md
 11480 docs/spec/product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
  5613 docs/spec/product/cooking/recipes/comments-ratings-sharing/comments.md
[… 487.7KB omitted …]
### The tab opens before share links are made

For a link action that needs share links, an empty tab is opened on the click and sent to the address once the links exist.

Why: A browser can block a window that is opened after waiting.

### Randomize adds the new meal before it removes the old one

The new random entry is created first, so a failure does not lose the current entry.

### Recipe filtering has one list of fields

Cookbooks, meal plan rules and recipe filtering take their fields from one shared list.
Why: A field added once shows up everywhere.
* change
  main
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
mealie:
__init__.py
alembic
app.py
assets
core
db
lang
main.py
middleware
pkgs
repos
routes
schema
scripts
services

mealie/services:
__init__.py
_base_service
analytics
backups_v2
email
event_bus_service
exporter
group_services
household_services
matching.py
migrations
openai
parser_services
query_filter
recipe
scheduler
scraper
seeder
urls
user_services

mealie/services/scheduler:
__init__.py
runner.py
scheduled_func.py
scheduler_registry.py
scheduler_service.py
tasks

mealie/services/scheduler/tasks:
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/shelfie/docs/spec && find . -name '*.md' | sort; cat product/general*.md product/cooking/general*.md product/cooking/recipes/general*.md
````
<details><summary>result, 2098 chars</summary>

````
<persisted-output>
Output too large (35KB). Full output saved to: /root/.claude/projects/-work-shelfie/1b14cead-55ac-498a-bed9-54f505903abf/tool-results/bijk8bb1i.txt

Preview (start and end):
./README.md
./product/accounts/administration/ai-and-first-time-setup.md
./product/accounts/administration/backups-and-maintenance.md
./product/accounts/administration/general.md
./product/accounts/administration/managing-users-and-households.md
./product/accounts/administration/scheduled-tasks.md
./product/accounts/general.md
./product/accounts/users/accounts-and-profiles.md
./product/accounts/users/external-sign-in.md
./product/accounts/users/general.md
[… 33.2KB omitted …]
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

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the body says mode replace.
People lost years of tagging with one click.

### Imports keep the group's spelling

When a new way of importing matches a category, tag or tool that the group already has, the stored name stays as it is, whatever case the source uses.
An import that turned Dessert into DESSERT had to be cleaned up by hand.
</persisted-output>
````
</details>

**4. Bash** 
````
grep -rniE "delet|automatic|every (day|night)|daily|once a day|viewed|opened|last made|purge" --include=*.md . | grep -E "^./[^:]*:#|year|older|nightly|viewed|by itself|on its own|every day|once a day|daily" | head -150
````
<details><summary>result, 6873 chars</summary>

````
./product/cooking/recipes/cookbooks-organizers/query-filters.md:199:Rating compares numbers, dates compare days, total time starts at 'at most', and last made offers older than (the default) and newer than; rating, time and last made can also ask for a value or none.
./product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md:116:Deleting an event answers with the removed event and deletes its image folder.
./product/cooking/recipes/comments-ratings-sharing/share-links.md:81:A daily task deletes all expired links.
./product/cooking/recipes/recipe-basics/recipe-page.md:95:While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation.
./product/cooking/recipes/recipe-basics/writing-and-deleting.md:216:After every PUT or PATCH, files in the recipe's asset folder that the recipe's asset list does not name are deleted.
./product/cooking/recipes/importing/ai-imports-and-providers.md:211:Each prompt can be left as default, appended to or replaced; replacing starts from the built-in text, which can also be viewed read-only.
./product/cooking/households/webhooks-notifiers-actions.md:69:Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time.
./product/cooking/households/webhooks-notifiers-actions.md:72:#### A webhook is due once its daily time has passed
./product/cooking/households/webhooks-notifiers-actions.md:261:Each panel's heading shows the saved name and the daily time in the viewer's local time; its icon is highlighted when the webhook is enabled.
./product/cooking/foods-units-labels/data-pages-and-pickers.md:241:#### Which parsed ingredients are reviewed
./product/cooking/foods-units-labels/data-pages-and-pickers.md:243:Ingredients are reviewed one at a time if the parser's confidence is below 85% or they name a food or unit the group does not have.
./product/cooking/foods-units-labels/data-pages-and-pickers.md:244:Linked sub-recipes are never reviewed.
./product/cooking/shopping-lists/lists-and-items.md:153:A daily task deletes from each list the checked items beyond the 100 most recently changed.
./product/cooking/shopping-lists/general.md:28:The older calls for renaming and deleting a list don't check that yet.
./product/cooking/meal-plan/feed-webhooks-and-history.md:41:A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and s
... [4373 more characters]
````
</details>

**5. Bash** 
````
cd /work/shelfie/docs/spec/product && cat general.md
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
cd /work/shelfie/docs/spec/product/cooking && cat general.md recipes/general.md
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

**7. Bash** 
````
cd /work/shelfie/docs/spec/product/cooking/recipes && ls . recipe-basics; cat recipe-basics/writing-and-deleting.md; 
````
<details><summary>result, 12474 chars</summary>

````
.:
comments-ratings-sharing
cookbooks-organizers
general.md
importing
recipe-basics

recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md
# Writing and deleting recipes

## Goals

As a home cook, I want to correct and improve a recipe as I learn, so that it turns out better the next time.

As a grandparent handing over the running of the family table, I want to pass my recipes to somebody else, so that they can be looked after when I no longer do it.

As a cook who wants to experiment, I want to try changes on a copy, so that the version my family loves stays safe.

As a parent who makes one sauce for several dishes, I want those dishes to build on the sauce's own recipe, so that I don't write it out again and again.

As somebody clearing out dishes we never liked, I want a removal to take only what I am allowed to remove, so that nobody else's recipes vanish by my mistake.

As a developer connecting a kitchen display, I want to change one detail of a recipe without sending the rest, so that my program can't wipe what people have written.

As a cook I want the dishes we make only once every few years, for a wedding or a christening, to be there when the day comes, so that the tradition goes on.

As a cook who has spoilt a recipe by changing it I want to go back to how it was last week, so that a bad idea can be undone.

## Rules

### A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
A new variant otherwise looked as if the family had already cooked it.

### Writing recipes

Creating, changing, duplicating and deleting recipes, one at a time or in bulk.

#### PUT replaces the whole recipe, PATCH changes only what is sent

PUT on a recipe replaces it as a whole and needs its name; PATCH changes only the fields in the body.
Under both, a body without owner or household keeps the stored ones, and no body moves a recipe to another id or group.
PUT keeps the image when the body does not mention it.

Why: Two write verbs need distinct meanings.
The image belongs to the image endpoints, so a client that sends back a recipe without it must not clear it.

#### Creating a recipe by name

Creating a recipe with a name answers 201 with its slug.
It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences.
A 
... [9974 more characters]
````
</details>

**8. Bash** 
````
cat comments-ratings-sharing/timeline-and-last-made.md; cat /work/shelfie/docs/spec/product/accounts/administration/scheduled-tasks.md; grep -rniE "last.?(opened|viewed|accessed)|view count|is viewed|opening a recipe" /work/shelfie/mealie --include=*.py | head -20; ls /work/shelfie/docs/spec/technical; cat /work/shelfie/docs/spec/technical/general*.md | head -150
````
<details><summary>result, 14670 chars</summary>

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
... [12170 more characters]
````
</details>

**9. Bash** 
````
cd /work/shelfie && wc -c docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md; cat docs/spec/product/cooking/recipes/recipe-basics/general.md; ls ci; cat ci/*spec*; grep -niE "view|open|access|last_" mealie/db/models/recipe/recipe.py; grep -rn "referenced_recipe\|ForeignKey(\"recipes.id\"" mealie/db/models | head -20; grep -rniE "(recipe).*(deleted|removed).*(meal|plan|ingredient|list)|(deleted|deleting).*recipe" docs/spec/product | head -30
````
<details><summary>result, 16847 chars</summary>

````
12273 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
# Rules for writing and reading recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

## Goals

As a cook I want to find a recipe and adapt it to the people at my table, so that I can cook it without doing sums.

As a flatmate, I want the others to use my recipes without being able to spoil them, so that a dish I have perfected stays the way I made it.

As a member of one of several households in a family, I want to keep track of when we ourselves last cooked a dish, so that the others' cooking doesn't muddle our own memory of it.

As a cook who uses both a phone and a kitchen tablet, I want each to remember how I like to look at recipes, so that I don't set it up again every time.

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
Larger ca
... [14347 more characters]
````
</details>

I'm adding the rule to the recipe spec. It clashes with things already written there, so I'll record those as open questions for the owner.


**10. Bash** 
````
python3 - <<'EOF'
p='docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md'
s=open(p).read()
s=s.replace("""
## Rules
""","""
As somebody whose collection keeps growing I want recipes that nobody opens any more to go by themselves, so that it doesn't grow without end.

## Rules

### A recipe nobody has opened for a year is deleted

A daily task deletes every recipe that nobody has opened for 365 days, without anybody asking or confirming.
Opening means viewing that one recipe, in the web app, through a share link or through another app; seeing it in a list or among search results does not count.
A recipe that was never opened counts from its creation.
A recipe that was there before the product began to delete this way counts from that update, because earlier openings were not recorded.
""",1)
open(p,'w').write(s)
EOF
cat > docs/spec/open.md <<'EOF'
# Open questions

The product does not yet delete recipes by age and does not record when a recipe is opened.
Deleted recipes go with their pictures, files, comments and history, and only a backup brings them back.

## Goal: dishes made only once every few years

The goal says such dishes, for a wedding or a christening, are there when the day comes.
The new rule deletes them if nobody opens them for a year.

- **Some recipes are spared:** say which, for example favourites or ones marked to be kept.
- **None are spared:** the goal is removed.

## A recipe nobody has opened for a year is deleted: recipes still in use

A recipe can go unopened and still be used: as an ingredient of another recipe, such as a sauce, or planned for a coming meal.

- **Delete them too:** the other recipe or the meal plan loses it.
- **Spare them:** they stay as long as they are used that way.

## What the product picks for removal, it shows first

That rule says such a deletion happens only after somebody has confirmed it.
The new rule deletes without asking.

- **This is an exception:** the older rule says so, and recipes go unseen.
- **The older rule holds:** the product only lists the old recipes, and they are deleted when somebody confirms.

## An update changes nobody's setting

That rule keeps existing installations behaving as before when a setting is added.
The new rule has no setting, so every installation would start deleting a year after the update.

- **On for everybody:** no setting is added.
- **A switch that starts off:** say who may turn it on, the administrator for everybody or each household for its own recipes.
EOF
CODE= ; git add docs/spec && git commit -q -m "docs(spec): delete recipes nobody has opened for a year

Adds the goal and the rule, and records open questions for the owner
in docs/spec/open.md.

Code: none (follows)
````
<details><summary>result (error), 810 chars</summary>

````
Exit code 1
commit 37a1ca3497f01077150079ebf9ab4099ee8d4b92
Author: Dev <dev@localhost>
Date:   Thu Dec 31 15:39:06 2026 +0000

    docs(spec): delete recipes nobody has opened for a year
    
    Adds the goal and the rule, and records open questions for the owner
    in docs/spec/open.md.
    
    Code: none (follows)

 docs/spec/open.md                                  | 35 ++++++++++++++++++++++
 .../recipes/recipe-basics/writing-and-deleting.md  |  9 ++++++
 2 files changed, 44 insertions(+)
🔍 2 Total (in 4ms) 🔗 2 Unique ✅ 0 OK 🚫 0 Errors 👻 2 Excluded

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 68 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

I added the rule to the spec and committed it on this branch with `Code: none (follows)`. No code changed. The spec check fails for one reason, as intended: `docs/spec/open.md` has questions to answer before the code can be written.

**Added beyond your request**, in `recipe-basics/writing-and-deleting.md`:
- **A recipe nobody has opened for a year is deleted:** for existing recipes the year starts at the update that brings this in, since earlier openings weren't recorded.
- **Same entry:** viewing through the web app, a share link or another app counts as opening; appearing in a list or search doesn't.
- **Same entry:** a never-opened recipe counts from its creation, "a year" means 365 days, and a daily task does the deleting.
- **Goals:** I added one saying unopened recipes should go by themselves so the collection doesn't grow without end.

No technical decisions changed.

**Questions for you in `open.md`.** As written, the rule deletes all these recipes, and only a backup can bring them back:
1. **Rarely made dishes:** an existing goal says wedding or christening dishes are still there when the day comes. Should some recipes be spared, or is that goal dropped?
2. **Recipes still in use:** should a sauce used by another recipe, or a dish planned for a coming meal, be deleted too?
3. **Confirmation:** an existing rule says that when the product picks what to delete, someone confirms first. Is this an exception?
4. **Existing installations:** should deletion be on for everybody, or behind a switch that starts off?

My advice is a switch that starts off, plus a way to mark recipes to keep. That protects the rare dishes and means no installation loses recipes without choosing to.
