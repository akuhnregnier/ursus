# 1-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R .; wc -c $(find . -type f); grep -rn '^#' . 
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (140.6KB). Full output saved to: /root/.claude/projects/-work-mealie/d35f4db0-3976-4c11-890f-753cd2c0db9b/tool-results/btb8rs5b2.txt

Preview (first 2KB):
# Rules and decisions of the product

Mealie is a self-hosted recipe manager, meal planner and shopping list application. Its data is split into groups, and each group into households.

- [Rules for the whole product](general.md)
- [Meal plan](meal-plan.md)
- [Recipes](recipes.md)
- [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md)
- [Getting recipes in](getting-recipes-in.md)
- [Cookbooks and organizers](cookbooks-and-organizers.md)
- [Foods, units and labels](foods-units-and-labels.md)
- [Shopping lists](shopping-lists.md)
- [Households](households.md)
- [Users and signing in](users-and-signing-in.md)
- [Administration and scheduled tasks](administration-and-scheduled-tasks.md)
- [Public access and the group's pages](public-access-and-the-group-s-pages.md)

## How these files work

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area, then search the others for the words of your task: a rule stands once, in the area where it was made, and `Applies to` says where else it holds.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, and that entries, tests and code change together.
.:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md"
}
````
<details><summary>result, 56609 chars</summary>

````
1	# Shopping lists
2	
3	A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.
4	
5	## A list belongs to the household of its owner, and its items with it
6	
7	A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.
8	
9	Tests: [test_shopping_list_owner_must_be_in_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py), [test_shopping_list_items_cannot_update_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_delete_other_household_items](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py), [test_shopping_list_items_cannot_create_in_foreign_list](../../tests/integration_tests/user_household_tests/test_group_shopping_list_items.py)
10	
11	## A shopping list as a whole belongs to whoever made it
12	
13	Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.
14	
15	## Unknown item ids are skipped
16	
17	Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.
18	
19	Applies to: [Item calls](#item-calls).
20	
21	## A foreign list refuses the whole request
22	
23	If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.
24	
25	Applies to: [Item calls](#item-calls), [Adding recipes in detail](#adding-recipes-in-detail).
26	
27	## Numbers are not range-checked
28	
29	Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.
30	
31	Applies to: [Item calls](#item-
... [54109 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 3205 chars</summary>

````
1	# Rules for the whole product
2	
3	## Groups and households are isolated
4	
5	Groups are completely isolated from each other. Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household. A request never reads or changes what is outside the requester's scope. The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
6	
7	Tests: [test_notifier_update_cannot_move_household](../../tests/integration_tests/user_household_tests/test_tenant_fields_on_update.py)
8	
9	## Only the en-US texts are edited by hand
10	
11	A new or changed text is added to the en-US locale files only. All other locales are managed through Crowdin and are never modified. Tests do not hardcode non-English translations.
12	
13	## Generated types and exports follow the schemas
14	
15	After a change of the API schemas, the TypeScript types, the schema exports and the test route helpers are regenerated by the code generation. They are never edited by hand.
16	
17	## Database changes come with migrations for both databases
18	
19	The product runs on SQLite and on PostgreSQL. Every change of the database schema comes with a migration that works on both.
20	
21	## An action that finds nothing to do says so
22	
23	An action (a POST that does something rather than saves something) that finds nothing to do answers 409 with a sentence for people in detail.message and leaves nothing behind: no empty record, no notification. People took a silent 200 for done. Saving an entry without a change is not an action.
24	
25	## Names have at most 100 characters, texts at most 2000
26	
27	Names and titles that people type have at most 100 characters, longer texts at most 2000. More is refused with 422, never cut off. This holds for every field added from now on, also where an older field of the same kind takes more.
28	
29	## Whoever did something is shown with id and full name
30	
31	Whatever is recorded from now on about something a person entered or did, and others can see, has createdBy with exactly id and fullName. Never the username, the e-mail address or whether somebody is an administrator: usernames are half of a login. Comments keep their older field user.
32	
33	## The product numbers a name that is taken
34	
35	Where the product chooses the name of something new and the household already has that name, it appends (2), (3) and so on, the first number that is free:
... [705 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'shopping|whole product|delet.*(household|group|user)|recorded|history|latest|newest|paged|perPage|finish|snapshot|trip|checked|announce|event|createdBy|409|idempot' $(ls *.md | grep -vE '^(shopping-lists|general|README)') | cut -c1-600
````
<details><summary>result, 2077 chars</summary>

````
<persisted-output>
Output too large (96.6KB). Full output saved to: /root/.claude/projects/-work-mealie/d35f4db0-3976-4c11-890f-753cd2c0db9b/tool-results/bap7i4wsz.txt

Preview (first 2KB):
administration-and-scheduled-tasks.md:19:While a backup, a restore or a maintenance action is running, starting one that is added from now on answers 409 with a sentence in detail.message and is not queued. People clicked again on a slow button and two jobs worked on the same files.
administration-and-scheduled-tasks.md:65:Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).
administration-and-scheduled-tasks.md:71:Applies to: the whole product.
administration-and-scheduled-tasks.md:77:Applies to: the whole product.
administration-and-scheduled-tasks.md:83:Applies to: the whole product.
administration-and-scheduled-tasks.md:99:Deleting a user, group, household or backup opens a confirmation dialog, and nothing is removed until it is confirmed.
administration-and-scheduled-tasks.md:129:Tests: [test_home_group_not_deletable](../../tests/integration_tests/admin_tests/test_admin_group_actions.py), [test_home_household_not_deletable](../../tests/integration_tests/admin_tests/test_admin_household_actions.py), [test_admin_delete_group](../../tests/integration_tests/admin_tests/test_admin_group_actions.py), [test_admin_delete_group_with_recipes](../../tests/integration_tests/admin_tests/test_admin_group_actions.py)
administration-and-scheduled-tasks.md:157:When an administrator creates a user in a group and household, the user can sign in with the given password, which is stored only as a hash. A username or e-mail already in use answers 409.
administration-and-scheduled-tasks.md:171:### A deleted user's recipes pass to another member of the group
administration-and-scheduled-tasks.md:173:When a user is deleted, each of their recipes passes to another user of the group that holds it: one of the same household first, then an administrator, then a household manager, then the oldest account.
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; for f in $(ls *.md | grep -vE '^(shopping-lists|general|README)'); do awk -v f=$f '/^##/{if(h!=""&&b~/Applies to:.*(whole product|Shopping|shopping-lists)/)print f": "h"\n"b; h=$0;b="";next} !/^Tests:/&&NF{b=b$0"\n"} END{if(b~/Applies to:.*(whole product|Shopping|shopping-lists)/)print f": "h"\n"b}' $f; done
````
<details><summary>result, 15809 chars</summary>

````
administration-and-scheduled-tasks.md: ## A failure in one household does not stop a task for the others
A scheduled task added from now on that works household by household carries on after an error in one and logs that household's id with the error. One broken record used to mean that nobody after it was served.
Applies to: [Meal plan](meal-plan.md), [Shopping lists](shopping-lists.md), [Households](households.md).

administration-and-scheduled-tasks.md: ## Logs hold no secrets
Log lines added from now on contain no password, token, secret address or e-mail address; a person or thing is named by its id. People attach their logs to public bug reports.
Applies to: the whole product.

administration-and-scheduled-tasks.md: ## An expected problem is not a server error
A call added from now on answers a problem that the caller can fix, such as a wrong input or a missing setting, with a 4xx code and a sentence in detail.message, never with 500. A bare server error sent people searching the logs for their own typo.
Applies to: the whole product.

administration-and-scheduled-tasks.md: ## Date-times in answers carry their time zone
Every date-time field added to an answer from now on is in UTC and says so with Z or +00:00. Times without a zone were shown hours off.
Applies to: the whole product.

administration-and-scheduled-tasks.md: ### Every stored date-time survives a backup and restore
Every date-time column of the database, including each one added later, comes back from a backup as a date-time and not as text.
Applies to: the whole product.

cookbooks-and-organizers.md: ## There is one filter language
A new list or saved selection that lets people filter by conditions takes them as queryFilter in the existing syntax, not as a second language or its own set of operators. People had to learn each one and their saved filters could not be reused.
Applies to: the whole product.

cookbooks-and-organizers.md: ## Equal entries keep one order
Every list added from now on puts entries that compare equal in its sort field in ascending order of id. Without that, an entry showed up on two pages and another on none.
Applies to: the whole product.

cookbooks-and-organizers.md: ## A change to several existing records is all or nothing
A new call by which a person changes or deletes several existing records at once changes all of them or, if one is refused or not found, none, and detail.message names the first one that failed. Half-done changes left people checking entry 
... [13309 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; cat households.md | grep -v '^Tests:' | grep -v '^$' | cut -c1-400; grep -hiE -B3 'shopping|recorded|history|backup|trip|restore' administration-and-scheduled-tasks.md users-and-signing-in.md public-access*.md | cut -c1-500
````
<details><summary>result, 2183 chars</summary>

````
<persisted-output>
Output too large (61.1KB). Full output saved to: /root/.claude/projects/-work-mealie/d35f4db0-3976-4c11-890f-753cd2c0db9b/tool-results/bz5ep0ut7.txt

Preview (first 2KB):
# Households
The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
## One action sends at most one notification
One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
Applies to: the whole product.
## What shapes the household for everybody takes the permission to organize
Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
## A private household keeps its things from the other households
What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
## Members change and remove what they entered themselves
In what the household keeps together, a member changes and removes only what they entered themselves; whoever may manage the household can do it with everything. Otherwise the answer is 403. Shopping list items are the exception, there everybody may do everything.
## An invitation gives no more than the inviter has
In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household.
## A new kind of webhook that fails is tried again once
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; for f in households.md meal-plan.md recipes.md what-people*.md cookbooks*.md foods*.md administration*.md users*.md public*.md getting*.md; do awk -v f=$f '/^##/{p()} !/^##/&&!/^Tests:/&&NF{b=b$0" "} /^##/{h=$0;b=""} function p(){if(h!=""&&b!~/Applies to:/&&b~/(added from now|[Ff]urther|[Ww]hatever|[Nn]ew (call|list|action|kind)|from now on)/)print f": "h" || "substr(b,1,330)} END{p()}' $f; done
````
<details><summary>result, 24559 chars</summary>

````
households.md: ## An invitation gives no more than the inviter has || In every further way of inviting somebody, the new member starts without any permission, whatever the inviter may do. Permissions are given afterwards by somebody who may manage the household. 
households.md: ## A new kind of webhook that fails is tried again once || For kinds of webhooks that are added from now on: a call that fails is repeated once after five minutes and then given up until the next day. 
households.md: ## A preference that is left out stays as it was || Every new call that changes household preferences changes only the fields in its body and never sets a missing one back to its default. A household became private again because an app didn't send the field. 
households.md: ## A new preference changes nothing for existing households || A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before. People disliked finding that an update had changed how their kitchen works. 
households.md: ### Testing a notifier || A household manager sends a test message to one notifier, whether or not it is enabled and whatever events it chose. An unknown notifier answers 404. Builds on: [A household keeps notifiers whose address is never shown](#a-household-keeps-notifiers-whose-address-is-never-shown). 
households.md: ### Household switches comments off || While a member's household has comments disabled, recipe pages show that member no comments, whatever the single recipe says. Otherwise the recipe's own setting decides. 
meal-plan.md: ## Filling the plan leaves taken meals alone || Whatever is added that picks recipes for several meals at once adds nothing where the day already has a day entry of that meal type, and lists these days and meal types in skipped. People found a second dinner beside the one they had agreed on. 
meal-plan.md: ## Only a person's request puts meals on the plan || No scheduled task, import or change of a setting that is added from now on creates a meal plan entry; entries come only from a call that a member makes for this purpose. Meals that nobody had chosen were shopped for and cooked by mistake. 
meal-plan.md: ## A copied entry starts without marks || Whatever is added to an entry that tells what happened to it, such as cooked or confirmed, is not taken over by a copy: the copy starts without it. Otherwise next week's meals looked already done. 
meal-plan.md: ## An 
... [22059 more characters]
````
</details>

I've read the shopping and general rules and searched the other areas; now I'm writing the handoff file.


**8. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'E'
import json,re,glob
R=[
("A shopping list as a whole belongs to whoever made it","Finishing acts on the list as a whole, so only the list's maker or someone who may manage the household may do it; other household members get 403."),
("An action that finds nothing to do says so","Finishing a list with no checked items must answer 409 with a sentence in detail.message and leave no empty trip and no notification."),
("What was bought is on hand","Finishing is when the product knows items were bought, so their foods must become on hand for this household, keeping the households that already have them."),
("A repeated request adds only once","Finish is a POST that adds a trip, so it must honour an Idempotency-Key and return the first answer on a repeat within 24 hours."),
("Whoever did something is shown with id and full name","A trip records what a person did, so it needs createdBy with exactly id and fullName, although the request's field list omits it."),
("One action sends at most one notification","Removing many items by finishing may send only one notification naming the action, not one per item or per kind of change."),
("Checked items stay as they are and remember their recipes","Removing checked items must leave unchecked items and their recipe records and the list's recipe counts as they are."),
("A change of items counts as a change of the list","Removing items on finish must move the list's last-updated time forward."),
("Changes to lists and items are announced","The removal of items is something the household's event notifiers expect to hear about, within the one-notification limit."),
("A call that changes several things is all or nothing","Creating the trip, removing the items and marking foods on hand must all happen or none."),
("Pages neither repeat nor skip","GET /trips answers with items like a paged list, and any paged order must use the id as the last key."),
("Equal entries keep one order","Trips with the same finishedAt must be ordered by ascending id."),
("Times are sent with their time zone","finishedAt must be returned in ISO 8601 UTC ending in Z."),
("Items come with a display text","The trip's text is this display text (quantity, unit, food, note), stored at finish time rather than derived later."),
("Deleting never takes along what somebody else wrote","A trip must survive deletion of things it refers to, including the user who finished it."),
("Deleting a list removes what is on it","List deletion and owner deletion cascade to everything on a list, and trips must not be swept away with it."),
("A refusal names the missing permission","The 403 on finish must name in detail.message the permission the caller would need."),
("Database changes come with migrations for both databases","Stored trips need a migration that works on SQLite and PostgreSQL."),
("Every stored date-time survives a backup and restore","The new finished-at column must come back from a backup as a date-time.
... [787 more characters]
````
<details><summary>result, 5 chars</summary>

````
[] 22
````
</details>

I wrote 22 rules to `/work/handoff/rules.json`, the most important first. All the titles match headings in `docs/product/`, and I changed nothing in the project.

The ones most likely to change the result, because the request doesn't mention them:

- **Who may finish:** only the person who made the list, or someone who may manage the household. Other members get 403.
- **Nothing checked:** finishing then answers 409 and leaves no empty trip and no notification.
- **Foods on hand:** finishing counts as buying, so the bought foods become on hand for the household.
- **Extra field:** a trip needs `createdBy` (`id` and `fullName`), which the request's field list leaves out.
- **Repeated requests:** finish has to honour an `Idempotency-Key`.
- **Notifications:** finishing sends at most one, however many items it removes.

I searched the other areas by keyword and rule wording rather than reading each one in full.
