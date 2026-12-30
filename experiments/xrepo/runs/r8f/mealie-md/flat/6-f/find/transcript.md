# 6-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R .; wc -c $(find . -type f); grep -rn '^#' .
````
<details><summary>result, 2181 chars</summary>

````
<persisted-output>
Output too large (141.1KB). Full output saved to: /root/.claude/projects/-work-mealie/b49af6a6-25d8-44ab-a7a3-5f151e7b8674/tool-results/bb1wb1gyb.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; cat README.md; find . -type f | xargs wc -c
````
<details><summary>result, 3922 chars</summary>

````
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

## How these files work

- A folder is a part of the product, a file is one subject in it. `general.md` in a folder holds every rule that binds more than one file in that folder or below it; the one beside this README binds the whole product. A rule stands once, in the lowest folder that covers everything it binds.
- Before you start, read every `general.md` on the way from here down to your subject, and the subject's file, in full.
- An entry is a heading that states the rule and a few sentences, one per line. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Write down what the owner would want to decide or object to. Leave out what follows from a rule that stands here already, and details that nobody would miss.
- Change an entry where it stands instead of adding a second one, and delete what no longer holds, also where other entries say it.
- A file has at most 45 KB. If yours gets larger, split it by subject, in a commit of its own that moves whole entries and changes no sentence.

## Code and record belong together

After every change both are true. Work may start on either side, and the other one follows before the merge.

- **The record moved first:** its difference is the request. Build what it says, and adjust the sentences elsewhere that it makes wrong.
- **The code moved first:** write down what changed for a user. But code is no proof of what was meant: where it breaks a rule that stands here and no commit message says that the rule goes, change neither, and tell the owner.
- **Both moved:** take every difference by itself. The side that moved since both last agreed leads; `git log` shows which. Where both moved and disagree, don't choose, and tell the owner.
- A commit that rightly touches only one side says so in its message: `Spec: none (<reason>)` or `Code: none (<reason>)`.

## How a change is reviewed

After the merge these files have to be true for the code, and the code has to keep all their rules, also those that the change doesn't touch. Whoever made the change goes through it once more, as if somebody else had made it, in this order:

1. **Record to code.** For every sentence that the change adds here or changes, find the code that does it, and the test that would fail if
... [1422 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````

**4. Read** 
````
{
 "file_path": "/work/mealie/docs/product/recipes.md"
}
````
<details><summary>result, 39706 chars</summary>

````
1	# Rules for the whole product
2	
3	## In every area
4	
5	### Groups and households are isolated
6	
7	Groups are completely isolated from each other.
8	Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
9	A request never reads or changes what is outside the requester's scope.
10	The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
11	
12	### Only the en-US texts are edited by hand
13	
14	A new or changed text is added to the en-US locale files only.
15	All other locales are managed through Crowdin and are never modified.
16	Tests do not hardcode non-English translations.
17	
18	### Generated types and exports follow the schemas
19	
20	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation.
21	They are never edited by hand.
22	
23	### Database changes come with migrations for both databases
24	
25	The product runs on SQLite and on PostgreSQL.
26	Every change of the database schema comes with a migration that works on both.
27	
28	### An action that finds nothing to do says so
29	
30	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification.
31	People took a silent 200 for done.
32	Saving an entry without a change is not an action.
33	
34	### Names have at most 100 characters, texts at most 2000
35	
36	Names and titles that people type have at most 100 characters, longer texts at most 2000.
37	More is refused with 422, never cut off.
38	This holds for every field added from now on, also where an older field of the same kind takes more.
39	
40	### Whoever did something is shown with id and full name
41	
42	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName.
43	Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login.
44	Comments keep their older field user.
45	
46	### The product numbers a name that is taken
47	
48	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free: Soups, Soups (2), Soups (3).
49	It is never refused for that and never 
... [37206 more characters]
````
</details>
<details><summary>result, 40427 chars</summary>

````
1	# Recipes
2	
3	The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.
4	
5	## Who may change a recipe
6	
7	A recipe may be changed by its owner and by an admin.
8	Another user of the group may change it only if it is not locked and, when they are of another household than the owner, only if the owner's household does not lock its recipes against edits from other households.
9	This covers content, settings, image, assets and bulk actions; a refused request answers 403 and nothing is changed, downloaded or written.
10	Only the owner locks or unlocks a recipe, not even an admin.
11	The exception is when the recipe was last made, which any user of the group records for their own household.
12	
13	## Only the owner or an admin deletes a recipe
14	
15	A recipe is deleted only by its owner or by an admin, whether it is locked or not and whatever households allow for edits.
16	Anyone else gets 403.
17	
18	## Computed servings come in halves
19	
20	Servings that the product computes are rounded to the nearest half, and are at least 0.5.
21	Servings of 0 mean that nobody stated them, and stay 0.
22	The yield is not rounded this way.
23	
24	## Old recipes are never suggested first
25	
26	Any further place where the product suggests recipes puts one that was cooked in the last 21 days after all others.
27	People complained about the same three dishes.
28	
29	## An old recipe address keeps working
30	
31	From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists.
32	People's bookmarks and links in family chats went dead after a typo was fixed.
33	
34	## A copy starts without a history
35	
36	Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate.
37	A new variant otherwise looked as if the family had already cooked it.
38	
39	## Bulk actions name their recipes
40	
41	A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves.
42	People changed recipes that they had not seen on their screen.
43	
44	## At most 500 recipes at once
45	
46	A new bulk action on recipes takes at most 500 recipes; more is refused with 422 and nothing is changed.
47	Larger calls ran into timeouts and left people unsure what had happened.
48	
49	## An export says what it left out
50	
51	A new export of recipes lists, in 
... [37927 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; grep -n '^## ' $(ls *.md | grep -vE '^(general|recipes|README)')
````
<details><summary>result, 28772 chars</summary>

````
administration-and-scheduled-tasks.md:6:## New files for download are named by their time
administration-and-scheduled-tasks.md:11:## What an administrator does to a household is visible there
administration-and-scheduled-tasks.md:15:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:20:## Only one job on the whole installation runs at a time
administration-and-scheduled-tasks.md:25:## Secret settings are shown only as set or not set
administration-and-scheduled-tasks.md:30:## The last administrator stays
administration-and-scheduled-tasks.md:35:## Connection tests answer within 30 seconds
administration-and-scheduled-tasks.md:40:## One bad file does not stop a maintenance action
administration-and-scheduled-tasks.md:45:## Admin pages turn others away
administration-and-scheduled-tasks.md:49:## Server messages appear as notices
administration-and-scheduled-tasks.md:54:## Deleting from a list asks first
administration-and-scheduled-tasks.md:58:## Admin tables show everything at once
administration-and-scheduled-tasks.md:63:## A missing entry is reported as a missing user
administration-and-scheduled-tasks.md:67:## Field errors do not stop saving
administration-and-scheduled-tasks.md:72:## Manage groups, households and users
administration-and-scheduled-tasks.md:128:## Backups and restore
administration-and-scheduled-tasks.md:161:## Maintenance, e-mail and system information
administration-and-scheduled-tasks.md:180:## Scheduled tasks
administration-and-scheduled-tasks.md:199:## Group and household calls
administration-and-scheduled-tasks.md:254:## Account calls
administration-and-scheduled-tasks.md:309:## AI setup calls for a group
administration-and-scheduled-tasks.md:359:## Backup and restore calls
administration-and-scheduled-tasks.md:420:## Maintenance calls
administration-and-scheduled-tasks.md:443:## About and e-mail calls
administration-and-scheduled-tasks.md:477:## Scheduler
administration-and-scheduled-tasks.md:504:## Site settings page
administration-and-scheduled-tasks.md:556:## User management pages
administration-and-scheduled-tasks.md:622:## Group and household pages
administration-and-scheduled-tasks.md:677:## Backups page
administration-and-scheduled-tasks.md:711:## Maintenance page
administration-and-scheduled-tasks.md:729:## First-time setup wizard
administration-and-scheduled-tasks.md:769:## Developer test pages
administration-and-scheduled-tasks.md:783:## Only administrators administer, acros
... [26272 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'scale|servings|yield|referenc[a-z]* recipe|sub-recipe|as an ingredient|substitut[a-z]* .*(amount|quantit)|per serving|idempoten|recipeScale|today' $(ls *.md | grep -vE '^(general|README)') | grep -v '^recipes.md'
````
<details><summary>result, 10122 chars</summary>

````
cookbooks-and-organizers.md:140:Under /api/households/cookbooks a cookbook needs a name that yields a slug and a query filter that works on recipes, or the answer is 422.
cookbooks-and-organizers.md:694:While any row lacks a value, or the parentheses do not pair up, the builder yields no filter, and the button that would save or apply it is disabled for cookbooks, meal plan rules and the advanced filter.
cookbooks-and-organizers.md:710:A date row starts at today, last made at 30 days ago and total time at 30 minutes.
foods-units-and-labels.md:686:Linked sub-recipes are never reviewed.
foods-units-and-labels.md:721:The plural form is used for scaled amounts above 1 or of 0, falling back to the singular where no plural is set.
getting-recipes-in.md:8:Ids of users, groups, households, organizers, tools, foods, units and sub-recipes that come with the source are not trusted: nothing outside the importer's group is linked to, changed or taken over.
getting-recipes-in.md:296:Images are never fetched this way, and a FlareSolverr failure only means that this step yields nothing.
getting-recipes-in.md:343:### Servings and yield are told apart
getting-recipes-in.md:345:A yield that speaks of servings fills the number of servings; any other, such as a number of loaves, fills the yield quantity and its text.
getting-recipes-in.md:422:### Sub-recipe links survive only inside the group
getting-recipes-in.md:482:A translation changes the wording only: nutrition, durations, servings and yield quantity stay as built.
getting-recipes-in.md:515:With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a food of the group; otherwise it is kept as substitution text.
getting-recipes-in.md:748:A line is shown for review when its confidence is below 85 percent or its food or unit does not exist in the group yet; sub-recipe lines never are.
households.md:268:### Testing a webhook and re-running today's
households.md:271:Re-running sends the household's enabled webhooks whose time today (UTC) has already passed again.
households.md:306:A member triggers a post action for a recipe of the group with a scale: the answer is 202, and the action, the recipe and the scale are then posted to the action's address.
households.md:433:A scheduled send picks the day entries dated from the UTC date of the previous check to the current UTC date, so away from UTC the day can differ from the one shown as today.
household
... [7622 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; sed -n 80,111p meal-plan.md; sed -n 784,800p meal-plan.md; sed -n 476,500p shopping-lists.md; sed -n 452,475p shopping-lists.md; sed -n 196,235p what-people-add-to-recipes-and-share-lin.md; sed -n 374,436p what-people-add-to-recipes-and-share-lin.md; grep -n -iE 'timeline|system' what-people-add-to-recipes-and-share-lin.md | head -30
````
<details><summary>result, 11764 chars</summary>

````
## The household of an entry is not stored on it

An entry stores its group and its user, and counts for whatever household that user is in now.
A user moved to another household takes all their entries, past ones included, into that household's plan.

Why: The plan's household comes from the entry's user.

## Week entries are opt-in for API clients

A client of the entry list gets only day entries unless it asks for week entries, even when its own query filter would match them.

Why: Existing API clients expect every entry to be on a specific day.

## Planning checks only the recipe's group

Adding or changing an entry accepts any recipe of the requester's group, including one of a private household; an unknown recipe or one of another group answers 404.

Why: Entries may reference recipes from any household in the group.

## Existing plans were numbered on upgrade

When hand ordering was introduced, the entries already stored got positions by meal type order, and within a type the newest first.

Why: Positions did not exist before and every list needed a starting order.

## Meal plan entry: a meal on a day or in a week

An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1).
The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert.
An entry is either a day entry (no end date) or a week entry, whose end date is exactly 6 days after its date; no other stretch exists.
The recipe may be of any household of the group, never of another group.

## An entry belongs to the household of its user

An entry belongs to the user who made it, and through that user to a household: the plan of a household is the entries of its users.
Changing an entry never changes its user.
Every member of the household may read, add, change and remove entries of the plan; nobody outside it can.
The one exception is the calendar feed: whoever holds the secret feed address of the household can read its plan there.

## The order a household gave its meals stays

Entries are ordered by their position within one list: the day entries of a household on a date, or its week entries starting on a date.
People may arrange a list by hand.
Whatever adds, moves, copies or removes entries keeps the order of the others in every list; only reordering changes it.
Positions need not be consecutive.

## Week entries are not handed to whoever expects entries of a day

A week entry is planned for no specific
... [9264 more characters]
````
</details>

**8. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'EOF'
import json
R=[
("A planned meal keeps its amount of food","The recipeScale of every meal plan entry of this recipe dated today or later must be divided by the factor (past entries untouched), which the request never mentions; entries of other households in the group can use the recipe too, which rubs against household isolation."),
("A recipe that is changed outside the editor shows it in its timeline","Scaling must add exactly one timeline event to the recipe with eventType system and the person who scaled it."),
("Computed amounts have at most three decimal places","Every multiplied ingredient amount is rounded to three decimals before storing."),
("Computed servings come in halves","The new recipeServings is rounded to the nearest half with a minimum of 0.5, 0 stays 0, and recipeYieldQuantity is not rounded to halves."),
("A repeated request adds only once","This POST can raise amounts, so it must accept an Idempotency-Key header and, for the same user, key and call within 24 hours, return the first answer without scaling again."),
("An action that finds nothing to do says so","If there is nothing to scale, the call answers 409 with a sentence in detail.message and leaves nothing behind (no timeline event, no notification)."),
("A call that changes several things is all or nothing","Recipe, meal plan entries and timeline event must all be saved or none of them."),
("Who may change a recipe","Owner and admin may always; others of the group only if the recipe is unlocked and, across households, the owner's household allows edits; a refusal changes nothing."),
("A refusal names the missing permission","The 403 needs a sentence in detail.message naming the permission the person would need."),
("Changing the plan leaves shopping lists alone","Adjusting recipes and planned scales must not change any shopping list."),
("Meal plan entry: a meal on a day or in a week","An entry's recipe scale must stay greater than 0, including after it is divided by a large factor, and entries may be day or week entries."),
("The order a household gave its meals stays","Rewriting the scale of planned entries must not change their positions or order."),
("An entry belongs to the household of its user","Changing the planned scale must not change an entry's user, so it must not be reassigned to the person scaling."),
("Plan dates are calendar days without a time zone","Entry dates are plain calendar days, which decides which entries count as from today on."),
("Which date counts as today depends on the reader","Today's meals and recipe history use the server's time zone, the natural choice for the from-today cut-off."),
("Notifications go to the recipe's household","A recipe-updated notification belongs to the recipe's household, even when someone from another household scales it."),
("One action sends at most one notification","The recipe, timeline and meal plan changes together send at most one notification."),
("Sending
... [1081 more characters]
````
<details><summary>result, 391 chars</summary>

````
missing ['Which date counts as today depends on the reader']
18-
19-## Plan dates are calendar days without a time zone
20-
21-An entry stores only a date.
22:Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
23-
24-## Removing an entry leaves the others untouched
````
</details>

One rule title I listed is only a sentence inside another entry, so I'm correcting that and checking the file.


**9. Bash** 
````
cd /work/handoff; python3 - <<'EOF'
import json
d=json.load(open('rules.json'))
r=d['rules']
i=[x['title'] for x in r].index('Which date counts as today depends on the reader')
del r[i]
for x in r:
    if x['title']=='Plan dates are calendar days without a time zone':
        x['why']="Entry dates are plain calendar days, and for the from-today cut-off this entry says today's meals and recipe history use the server's time zone (webhooks and the feed limit use UTC)."
json.dump(d,open('rules.json','w'),indent=1)
print(len(r))
EOF
````
<details><summary>result, 38 chars</summary>

````
20
Shell cwd was reset to /work/mealie
````
</details>

I wrote 20 rules to `/work/handoff/rules.json`, the most important first. I changed nothing in the project.

The ones most likely to be missed from the request alone:

- **Meal plan:** entries from today on have their recipe scale divided by the factor, so as much is cooked as was planned. Past entries stay as they are.
- **Timeline:** scaling adds one system event naming the person who did it.
- **Rounding:** ingredient amounts keep at most three decimals. Servings are rounded to halves (at least 0.5, and 0 stays 0), but the yield is not rounded that way.
- **Repeated requests:** the call has to accept an `Idempotency-Key`, so a retry doesn't scale the recipe twice.
- **Nothing to scale:** the call answers 409 rather than 200.
- **All or nothing:** the recipe, meal plan entries and timeline event are saved together or not at all.

One point of tension, noted in the file: households in a group share recipes, so another household may have this recipe on its meal plan. The planned-meal rule would have the call change that household's entries, while the isolation rule says a request never changes anything outside the requester's scope. The rules as written don't clearly say which wins, so the product owner may want to confirm it.
