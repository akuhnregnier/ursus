# 0-1 / do


**1. Bash** 
````
cat docs/spec/README.md && ls -R docs/spec && git status && git log --oneline | head -15 && git branch -a
````
<details><summary>result, 8425 chars</summary>

````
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
- A goal is one sentence, under the heading of its subject. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` and `stories/` a user would understand every word.
- Write down what the owner would want to d
... [5925 more characters]
````
</details>

**2. Bash** 
````
cd /work/shelfie/docs/spec && ls product/cooking/recipes/recipe-basics stories/cooking/recipes; cat product/general.md product/cooking/general.md product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 2085 chars</summary>

````
<persisted-output>
Output too large (44.7KB). Full output saved to: /root/.claude/projects/-work-shelfie/b9ed31f9-1964-46ea-8236-593b9ffb7e05/tool-results/bhv7mttce.txt

Preview (first 2KB):
product/cooking/recipes/recipe-basics:
general.md
pictures-files-exports.md
recipe-page.md
search-and-suggestions.md
writing-and-deleting.md

stories/cooking/recipes:
comments-ratings-sharing.md
cookbooks-organizers.md
general.md
importing.md
recipe-basics.md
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

...
</persisted-output>
````
</details>

**3. Bash** 
````
cat stories/general.md stories/cooking/general.md stories/cooking/recipes/general.md stories/cooking/recipes/recipe-basics.md product/cooking/recipes/recipe-basics/recipe-page.md product/cooking/recipes/comments-ratings-sharing/timeline-and-last-made.md
````
<details><summary>result, 26499 chars</summary>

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
... [23999 more characters]
````
</details>

**4. Bash** 
````
grep -rniE "delet|last made|last opened|opened|viewed|automatic|scheduled|every (day|night)|daily|backup" product stories technical --include=*.md | grep -E "^[^:]+:(#|.*(automatic|daily|night|opened|viewed|every day|year))" | head -90; cat product/accounts/administration/scheduled-tasks.md product/accounts/administration/backups-and-maintenance.md
````
<details><summary>result, 26815 chars</summary>

````
product/cooking/recipes/cookbooks-organizers/cookbooks.md:103:A cookbook can be opened by id or slug, but is changed and deleted by id only: PUT with a slug fails with 500 and DELETE with a slug with 400.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:116:A stored filter is checked when a cookbook is saved, not when the cookbook is listed or opened.
product/cooking/recipes/cookbooks-organizers/cookbooks.md:126:When a cookbook is opened, a value in the form of a UUID is always looked up as an id, never as a slug.
product/cooking/recipes/comments-ratings-sharing/share-links.md:67:A daily task deletes all expired links.
product/cooking/recipes/recipe-basics/recipe-page.md:81:While editing, an image pasted from the clipboard is previewed in a dialog and becomes the recipe picture only on confirmation.
product/cooking/recipes/importing/ingredient-parsing.md:93:After parsing, a first screen says how many lines were parsed automatically and how many need review.
product/cooking/recipes/importing/ai-imports-and-providers.md:91:A video's subtitles, uploaded or automatic, are used in the order English, French, Spanish, German, Italian; without any, the audio is transcribed.
product/cooking/recipes/importing/ai-imports-and-providers.md:197:Each prompt can be left as default, appended to or replaced; replacing starts from the built-in text, which can also be viewed read-only.
product/cooking/recipes/importing/web-pages-and-pasted-input.md:202:The user still has to press the button; nothing is submitted automatically.
product/cooking/households/webhooks-notifiers-actions.md:55:Under /api/households/webhooks household managers add, read, change and remove webhooks: name, address, whether enabled, and a daily time.
product/cooking/households/webhooks-notifiers-actions.md:58:#### A webhook is due once its daily time has passed
product/cooking/households/webhooks-notifiers-actions.md:247:Each panel's heading shows the saved name and the daily time in the viewer's local time; its icon is highlighted when the webhook is enabled.
product/cooking/households/webhooks-notifiers-actions.md:268:The fields keep what was typed when the dialog is opened again.
product/cooking/households/webhooks-notifiers-actions.md:272:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
product/cooking/foods-units-labels/data-pages-and-pickers.md:67:The create dialog is emptied after something is creat
... [24315 more characters]
````
</details>

**5. Bash** 
````
cat product/general.md product/cooking/general.md
````
<details><summary>result, 27929 chars</summary>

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
... [25429 more characters]
````
</details>

**6. Bash** 
````
cat product/cooking/recipes/general.md product/cooking/recipes/recipe-basics/general.md product/cooking/recipes/recipe-basics/writing-and-deleting.md
````
<details><summary>result, 17571 chars</summary>

````
# Rules for everything about recipes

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

A way of importing added from now on stores reviews and remarks that come with a recipe as its notes, with the source's author name in the note's title if there is one, and writes no comments.
Strangers' words appeared under the importer's name.

### Section headings stay headings

A way of importing added from now on keeps ingredients and steps in the source's order and puts each section heading in the title of the first entry of its section, never as an ingredient or step of its own.
Headings such as For the sauce ended up on shopping lists.

### Organizers put on many recipes are added

A new way of putting categories, tags or tools on several recipes adds them to what each recipe has; it replaces them only when the
... [15071 more characters]
````
</details>

**7. Bash** 
````
cat technical/stored-data.md technical/database.md; grep -rniE "last.?opened|view count|last viewed|recipe.*(is )?(viewed|opened)" product technical; cd /work/shelfie; ls mealie/services/scheduler/tasks; grep -rnE "last_viewed|last_opened|date_viewed|date_accessed" mealie --include=*.py | head
````
<details><summary>result, 1642 chars</summary>

````
# Stored data

## Decisions

### A day of cooking counts as its end

Dates picked for cooking are stored as 23:59:59 local time of that day.

Why: So that the entry comes after the recipe's creation on the same day.

### The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.

Why: The plan's household comes from the entry's user.

### Generated subjects are stored as text keys

Subjects written by the product are stored as a language-neutral key, for meals together with the cook's full name.

Why: A stored translated sentence would be in one language only, while each viewer should read it in their own.
# Database

## Constraints

### Database changes come with migrations for both databases

Every change of the database schema comes with a migration that works on both.
product/cooking/foods-units-labels/data-pages-and-pickers.md:230:Linked sub-recipes are never reviewed.
product/cooking/meal-plan/general.md:47:The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
product/accounts/administration/backups-and-maintenance.md:292:The Details button opens a dialog with the sizes of the temporary, backups, groups, recipes and user directories, fetched again each time it is opened.
__init__.py
create_timeline_events.py
delete_old_checked_shopping_list_items.py
post_webhooks.py
purge_expired_share_tokens.py
purge_group_exports.py
purge_password_reset.py
purge_registration.py
reset_locked_users.py
````
</details>

**8. Bash** 
````
python3 - <<'E'
p='docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
rep("A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.\nAnyone else gets 403.\n",
"A person can delete a recipe only as its owner or as an admin, whether it is locked or not and whatever households allow for edits.\nAnyone else gets 403.\nBesides that, the product itself deletes recipes that nobody has opened for a year.\n")
rep("### Computed servings come in halves\n",
"""### A recipe that nobody has opened for a year is deleted

A daily task deletes every recipe that nobody has opened for a year, without asking anybody, whoever owns it and also if it is locked.
It goes like any recipe that is deleted, with its picture, files and everything written about it.

Why: The collection keeps growing.

### What counts as opening a recipe

A recipe is opened when anybody looks at that one recipe: a member, a visitor, somebody with a share link or a program that asks for it.
Seeing it in a list or search, and exporting or backing it up, does not count.
Opening a recipe also counts for the recipes it uses as ingredients.
The year starts anew with each opening.
For a recipe never opened it starts when the recipe is created, and for one that was there before this rule, no earlier than the update that brings the rule.

### Computed servings come in halves
""")
open(p,'w').write(s)
p='docs/spec/stories/cooking/recipes/recipe-basics.md'
s=open(p).read()
rep("As a home cook, I want to correct and improve","As somebody looking after a collection that keeps growing, I want recipes that nobody opens any more to go by themselves, so that it holds what we still use.\n\nAs a home cook, I want to correct and improve")
open(p,'w').write(s)
E
cat > docs/spec/open.md <<'E'
# Open questions

## A recipe that nobody has opened for a year is deleted: dishes made once in years

The goals for writing and deleting recipes say that a dish made only every few years, for a wedding or a christening, is there when the day comes.
The new rule deletes it, with all that was written about it, if nobody opens it for a year. The product has no way yet to delete it.

- **The goal goes:** the rule stands as written, and such dishes survive only if somebody opens them every year.
- **The goal stays, with a way to keep a recipe:** somebody marks recipes that are never deleted. Say who may mark them.
- **The goal stays, without a mark:** the rule has to change, for instance to a much longer time.

## What the product picks for removal, it shows first

That rule says that where the product picks what is deleted, nothing goes until a person confirms. It is worded for calls.
The new rule deletes by itself, as you asked. The product does not delete recipes this way yet.

- **Automatic means without asking:** the new rule stands, as an exception 
... [392 more characters]
````
<details><summary>result, 5979 chars</summary>

````
Traceback (most recent call last):
  File "<stdin>", line 7, in <module>
  File "<stdin>", line 5, in rep
AssertionError: A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
Anyone else gets 403.

11101 docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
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

##
... [3479 more characters]
````
</details>

**9. Bash** 
````
python3 - <<'E'
def edit(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
d='docs/spec/product/cooking/recipes/recipe-basics/'
edit(d+'general.md',[("A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.\nAnyone else gets 403.\n",
"A person can delete a recipe only as its owner or as an admin, whether it is locked or not and whatever households allow for edits.\nAnyone else gets 403.\nThe product itself deletes recipes that nobody has opened for a year.\n")])
edit(d+'writing-and-deleting.md',[("### Writing recipes\n",
"""### A recipe that nobody has opened for a year is deleted

A daily task deletes every recipe that nobody has opened for a year, without asking, whoever owns it and also if it is locked.
It goes like any deleted recipe, with its picture, files and everything written about it.

Why: The collection keeps growing.

### What counts as opening a recipe

A recipe is opened when anybody looks at that one recipe: a member, a visitor, somebody with a share link or a program that asks for it.
Seeing it in a list or search, exporting it and backing it up do not count.
Opening a recipe also counts for the recipes it uses as ingredients.
The year starts anew with each opening.
For a recipe never opened it starts when the recipe is created, and for one that was there before this rule, no earlier than the update that brings the rule.

### Writing recipes
""")])
edit('docs/spec/stories/cooking/recipes/recipe-basics.md',[("As a home cook, I want to correct and improve","As somebody looking after a collection that keeps growing, I want recipes that nobody opens any more to go by themselves, so that it holds what we still use.\n\nAs a home cook, I want to correct and improve")])
E
git diff; git status --short
````
<details><summary>result, 3410 chars</summary>

````
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/general.md b/docs/spec/product/cooking/recipes/recipe-basics/general.md
index f0c648b..b732e93 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/general.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/general.md
@@ -14,8 +14,9 @@ The exception is when the recipe was last made, which any user of the group reco
 
 ### Only the owner or an admin deletes a recipe
 
-A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
+A person can delete a recipe only as its owner or as an admin, whether it is locked or not and whatever households allow for edits.
 Anyone else gets 403.
+The product itself deletes recipes that nobody has opened for a year.
 
 ### Computed servings come in halves
 
diff --git a/docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md b/docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
index aec3ea9..a5faa4b 100644
--- a/docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
+++ b/docs/spec/product/cooking/recipes/recipe-basics/writing-and-deleting.md
@@ -7,6 +7,21 @@
 Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
 A new variant otherwise looked as if the family had already cooked it.
 
+### A recipe that nobody has opened for a year is deleted
+
+A daily task deletes every recipe that nobody has opened for a year, without asking, whoever owns it and also if it is locked.
+It goes like any deleted recipe, with its picture, files and everything written about it.
+
+Why: The collection keeps growing.
+
+### What counts as opening a recipe
+
+A recipe is opened when anybody looks at that one recipe: a member, a visitor, somebody with a share link or a program that asks for it.
+Seeing it in a list or search, exporting it and backing it up do not count.
+Opening a recipe also counts for the recipes it uses as ingredients.
+The year starts anew with each opening.
+For a recipe never opened it starts when the recipe is created, and for one that was there before this rule, no earlier than the update that brings the rule.
+
 ### Writing recipes
 
 Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
diff --git a/docs/spec/stories/cooking/recipes/recipe-basics.md b/docs/spec/stories/cooking/recipes/recipe-basics.md
index a1ea848..d756d9
... [910 more characters]
````
</details>

The spec text is written. I'm checking the last points, then committing.


**10. Bash** 
````
git add docs/spec && git commit -q -F - <<'E'
docs: add automatic deletion of recipes that nobody opens

The spec now says that a daily task deletes each recipe that nobody
opened for a year. docs/spec/open.md contains two questions for the
owner. Answer them before you write the code.

Code: none (follows)
E
git status --short; git log --stat -1 | tail -8
````
<details><summary>result, 398 chars</summary>

````

 docs/spec/open.md                                      | 18 ++++++++++++++++++
 .../product/cooking/recipes/recipe-basics/general.md   |  3 ++-
 .../recipes/recipe-basics/writing-and-deleting.md      | 15 +++++++++++++++
 docs/spec/stories/cooking/recipes/recipe-basics.md     |  2 ++
 4 files changed, 37 insertions(+), 1 deletion(-)
````
</details>

I wrote the rule into the spec and committed it on `change` with `Code: none (follows)`: a daily task deletes any recipe that nobody has opened for a year.

**Answer the two questions in `docs/spec/open.md` before the code is written.** CI stays red while that file exists.
- **Rare dishes:** an existing goal says dishes made every few years, such as for a wedding, are still there when needed. The new rule would delete them.
- **Confirmation:** an existing rule says that when the product picks what to delete, a person confirms first. You asked for automatic deletion.

Deletion also removes comments, history, ratings and pictures. The only way back is restoring a backup of the whole installation.

What I added beyond your request (please check):
1. **What counts as opening a recipe:** members, visitors, share links and other programs count; lists, search, exports and backups don't.
2. **What counts as opening a recipe:** existing recipes get at least a full year from the update; never-opened new ones, a year from creation.
3. **A recipe … is deleted:** no exceptions, including locked recipes, and nobody is asked.
4. **What counts as opening a recipe:** opening a dish also counts for the recipes it uses as ingredients, such as a sauce.
5. **Only the owner or an admin deletes a recipe:** now limits people only, since the product deletes too.
6. **Goal under Writing and deleting recipes:** I worded a new one from "the collection keeps growing".

No decisions changed.
