# 3-f / find


**1. Bash** 
````
cd /work/mealie/docs/product && cat README.md; ls -R .; wc -c $(find . -type f); grep -h '^#' -r . 
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (88.2KB). Full output saved to: /root/.claude/projects/-work-mealie/8e3d347d-d36d-445e-80c9-cceb79c6c55d/tool-results/b6otj73qi.txt

Preview (start and end):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it bind
[… 86.2KB omitted …]
### A call for several things does all or nothing
### Times carry their time zone
### A name is never blank
### One action sends at most one notification
### Sending out never holds up or undoes an action
### A stored secret is written, not read back
### A refusal names the missing permission
### Signing in leads back to where one was going
### An expired session loses nothing typed
### Secrets don't go into the query string
### A personal choice follows the person
### Logs hold no secrets
### An expected problem is not a server error
### Date-times in answers carry their time zone
### Every stored date-time survives a backup and restore
### Addresses that leave the app use BASE_URL
### An update changes nobody's setting
## In several areas
### Moving to another household takes nothing away
### Temporary files are removed when the work ends
### Only a successful registration uses up an invitation
### Permissions don't move to another household
### A dead invitation says so before the form
### Access uses the rights of the moment
### Scheduled messages are not sent late in a heap
### Running a scheduled task twice adds nothing twice
### Maintenance leaves the files of existing recipes
### A failure in one household does not stop a task for the others
### A replaced picture gets a new address
### Uploaded photos lose their hidden data
# Rules and decisions of the product
## How these files work
## Code and record belong together
## How a change is reviewed
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/8e3d347d-d36d-445e-80c9-cceb79c6c55d/tool-results/b6otj73qi.txt",
 "allow_large": true
}
````
<details><summary>result, 100195 chars</summary>

````
1	# Rules and decisions of the product
2	
3	Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.
4	
5	## How these files work
6	
7	- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
8	- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
9	- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
10	- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
11	- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
12	- A file has at most 20 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.
13	
14	## Code and record belong together
15	
16	After every change both are true. Work may start on either side, and the other one follows before the merge.
17	
18	- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
19	- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
20	- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
21	- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.
22	
23	## How a change is reviewed
24	
25	After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:
26	
27	1. **Record to code.** For every sentence that the change adds here
... [97695 more characters]
````
</details>

**3. Bash** 
````
cat general.md
````
<details><summary>result, 19472 chars</summary>

````
# Rules for the whole product

## In every area

### Groups and households are isolated

Groups are completely isolated from each other.
Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
A request never reads or changes what is outside the requester's scope.
The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.

### Only the en-US texts are edited by hand

A new or changed text is added to the en-US locale files only.
All other locales are managed through Crowdin and are never modified.
Tests do not hardcode non-English translations.

### Generated types and exports follow the schemas

After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
They are never edited by hand.

### Database changes come with migrations for both databases

The product runs on SQLite and on PostgreSQL.
Every change of the database schema comes with a migration that works on both.

### An action that finds nothing to do says so

An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
People took a silent 200 for done.
Saving an entry without a change is not an action.

### Names have at most 100 characters, texts at most 2000

Names and titles that people type have at most 100 characters, longer texts at most 2000.
More is refused with 422, never cut off.
This holds for every field added from now on, also where an older field of the same kind takes more.

### Whoever did something is shown with id and full name

Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
Comments keep their older field user.

### The product numbers a name that is taken

Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
It is never refused for that and never has the same name twice.
A name that a person gave is taken as it is.

### What the product picks for removal, it shows first

Where the p
... [16972 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product/cooking && cat general.md
````
<details><summary>result, 17538 chars</summary>

````
# Rules for cooking: recipes, meals and households

## Members change and remove what they entered themselves

In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything.
Otherwise the answer is 403.
Shopping list items are the exception, there everybody may do everything.

## Integration and rule lists are paged, newest first

The lists of webhooks, notifiers, recipe actions, meal plan rules and members return page 1 with 50 entries unless page and perPage say otherwise, newest created first unless an order is asked for. perPage=-1 returns everything.

## A bad list query is refused

These paged lists accept a query filter and an order.
A query filter that cannot be applied answers 400, and ordering by random without a paginationSeed is refused.

## Another household's item does not exist

Reading, changing or removing a webhook, notifier, recipe action or meal plan rule by an id that is unknown or belongs to another household answers 404.

## A change replaces the whole object

PUT on preferences, webhooks, notifiers and meal plan rules is not a partial change: an optional field left out goes back to its default, not to the stored value.
A notifier's address is the exception and is kept.

## Some household reads need no permission

Any member may read the household, its preferences and statistics, its recipe actions and its meal plan rules; none of these asks for one of the four permissions.

## Editors save on a button

Household preferences, webhooks, notifiers and meal plan rules are changed only when their save or update button is pressed.
Member permissions are the exception and save on the click.

## Most changes are confirmed only by the screen

Saving or deleting webhooks, notifiers, rules, recipe actions and permissions shows no success message.
Only the household preferences report the result of saving.

## Lists follow the server after a change

After a webhook, notifier, meal plan rule or recipe action is changed or removed, the web app fetches that list again.

## A change never moves an item to another household

Changing a webhook, notifier, recipe action or meal plan rule keeps its stored group and household, whatever ids the request body names; the call succeeds and the foreign ids are ignored.

Why: An update must not be able to move a stored item out of the scope of the household that is changing it.

## A planned meal keeps its amount
... [15038 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product/cooking/recipes && cat general.md cookbooks-organizers/general.md cookbooks-organizers/cookbooks.md
````
<details><summary>result, 15219 chars</summary>

````
# Rules for everything about recipes

## Where comments are switched off, nobody writes

If a recipe has comments switched off (settings.disableComments), nothing that people write can be added to it: 403.
What stands there already stays readable.
The older call for a new comment doesn't check that yet.

Holds in: [The recipe page](recipe-basics/recipe-page.md), [Comments](comments-ratings-sharing/comments.md).

## An import says that the recipe is already there

Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf.
Families collected the same dish several times without noticing.

Holds in: [Writing and deleting recipes](recipe-basics/writing-and-deleting.md), [Importing web pages](importing/web-pages-and-pasted-input.md), [Migrations and bulk imports](importing/migrations-bulk-and-zip.md).

## What narrows recipes can be saved as a cookbook

Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter.
People found a useful selection and then could not keep it as a cookbook.

Holds in: [Recipe search and suggestions](recipe-basics/search-and-suggestions.md), [Query filters](cookbooks-organizers/query-filters.md).

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it.
Otherwise nobody understands why the dish came out differently.

Holds in: [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).

## A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation.
A copy claimed to have been cooked for years.

Holds in: [Share links](comments-ratings-sharing/share-links.md), [Timeline and last made](comments-ratings-sharing/timeline-and-last-made.md), [Writing and deleting recipes](recipe-basics/writing-and-deleting.md).

## Folders of another app become tags

A migration added from now on turns the folders, collections or cookbooks of the source into tags on the recipes and creates no cookbook.
People found their m
... [12719 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product/cooking && sed -n '1,75p' recipes/cookbooks-organizers/query-filters.md; grep -n -i -B3 -A6 'private\|cookbook' households/preferences-and-profile.md; grep -n -i -A5 'cookbook' households/webhooks-notifiers-actions.md
````
<details><summary>result, 7767 chars</summary>

````
# Filtering lists with query filters

## A visitor's query filter cannot widen what is public

What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.

## A saved filter says what it can no longer find

A new response that explains a saved query filter lists in unknownValues each category, tag or tool id or name in it that the group no longer has.
A cookbook went empty and nobody could tell why.

## Query filters

The queryFilter that list requests accept and that cookbooks store.

### Query filter: conditions joined by AND, OR and parentheses

A query filter is a string of conditions 'field operator value', joined by AND and OR and grouped by parentheses.
A field may reach through relations (tags.name, recipeIngredient.food.label.id) and be written in camelCase or snake_case.
Operators: =, <>, >, <, >=, <=, IS, IS NOT, IN, NOT IN, CONTAINS ALL, LIKE, NOT LIKE; the list operators take `[a, b]`.
Quoted values may contain commas, brackets, parentheses and keywords.

### How filter values are compared

Text is compared ignoring case.
NULL is matched with IS and IS NOT.
Dates and booleans are read from their text. $NOW stands for the current time, optionally shifted by a whole number of y, m, d, H, M or S, as in $NOW-30d.

### Conditions on related entries count each record once

On a relation such as tags, IN matches a record with any of the values, NOT IN one with none of them and CONTAINS ALL one with each of them.
Each condition may be met by a different entry.
A record appears once, so pages are full and totals right.

### A broken filter is refused, not ignored

A list request whose queryFilter cannot be applied (unbalanced parentheses, unknown field, value unfit for the field, LIKE on a non-text field) gets 400.
A cookbook whose stored filter cannot be read is still returned, with an empty parsed queryFilter.

### lastMade and rating in recipe filters depend on who asks

For a signed-in user, lastMade is when their household last made the recipe, never made counting as long ago, and rating is their own rating, else the recipe's.
An anonymous filter or sort on lastMade gets 400; only a public cookbook's own filter may use it, read for the cookbook's household.

## Reading a query filter

How the text of a queryFilter is read: joining conditions, values, special cases and errors.

### AND does not bind tighter than
... [5267 more characters]
````
</details>

**7. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json,subprocess,glob
r=[
("A private household keeps its things from the other households","A cookbook of another household that has privateHousehold on can't be copied and answers 404, even though the older read calls still show it."),
("What shapes the household for everybody takes the permission to organize","Copying adds a cookbook, so it needs canOrganize (else 403), although the older create call doesn't check it and must not be taken as the model."),
("A household has at most 30 cookbooks","A copy that would be the 31st in one's own household answers 409 with a sentence for people; the older create call has no such check."),
("Nothing becomes public by itself","The copy starts with public off even when the original is public."),
("A new cookbook that the product makes goes to the end","The copy's position is the highest in one's own household plus one, not the original's position or the default 1."),
("The product numbers a name that is taken","Without a name in the body, a name the household already has gets (2), (3) and so on (first free, including when copying one's own), while a name the person gave is used as it is."),
("A repeated request adds only once","The call must accept an Idempotency-Key header: the same user and key on the same call within 24 hours gets the first answer and no second copy."),
("A refusal names the missing permission","The 403 must carry a sentence in detail.message naming the organize permission."),
("Names have at most 100 characters, texts at most 2000","A name in the body over 100 characters is refused with 422 and not cut off, although older cookbook names have no limit."),
("Spaces alone are no text","A name added in this body should be trimmed and must never yield a blank cookbook name."),
("Saving a cookbook checks name and filter and sets the slug","The copy needs a name that yields a slug (else 422), gets its own slug rather than the original's, and its filter is subject to the save check, which an old stored filter may fail."),
("Numbered slugs for equal names","Slugs are unique across the group, so a copy with the same name gets a numbered slug, and after -9 the call is refused with 400."),
("Changes to categories, tags and cookbooks are announced","Creating the copy publishes the cookbook-created event to subscribers."),
("One action sends at most one notification","The copy sends no more than one notification."),
("Sending out never holds up or undoes an action","The announcement goes out after the answer and its failure leaves the copy in place."),
("The group reads a cookbook, only its household changes it","Any member may read, hence copy, another household's cookbook in the group, but the copy belongs to the requester's household and only that household changes it."),
("An expected problem is not a server error","Caller-fixable problems, such as a slug given in place of the id or an unusable stored filter, must answer 4xx with detail.mess
... [828 more characters]
````
<details><summary>result, 5 chars</summary>

````
[] 20
````
</details>

I was writing the list of rules for the cookbook copy to `/work/handoff/rules.json`. It's saved with 20 rules, and I checked that each title matches a heading in `docs/product/`. I changed nothing in the project.

The ones most likely to be missed, because the existing create call doesn't do them or behaves differently:

- **Private households:** their cookbooks can't be copied by other households (404).
- **Permission:** copying needs `canOrganize`, otherwise 403 with the permission named.
- **Limit:** a household can have at most 30 cookbooks; a 31st gets 409.
- **Visibility:** the copy starts as not public.
- **Name and position:** an automatic name gets (2), (3) and so on if taken, and the copy goes to the end of the list.
- **Repeated requests:** the call must honour an `Idempotency-Key` header.
