# 3-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R; grep -rn '^#' . ; wc -c $(find . -type f)
````
<details><summary>result, 2210 chars</summary>

````
<persisted-output>
Output too large (140.7KB). Full output saved to: /root/.claude/projects/-work-mealie/e2b0e514-5f07-43e9-9e04-44746985bd76/tool-results/b0jczwpig.txt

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

- One file per area; what holds for the whole product is in [general.md](general.md). Read that one and the file of your area. A rule stands once, in the area where it was made, and `Applies to` says where else it holds. There it is listed under `Also holds here`: read those that could matter for your task.
- An entry is a heading and a few sentences. It says what the product does or has to do, as it is now, in words that a user would understand: no history, no plans, no code.
- Change an entry where it stands instead of adding a second one, delete what no longer holds, and put something new into the area it belongs to. Other entries may refer to the one you change.
- `Tests:` names the tests that prove an entry, as links with the name of the test: `Tests: [test_name](../../tests/path/to/file.py)`. Every new entry has such a line, or `Tests: none, because ...`. Many older entries have none yet.

CI checks that links and tests exist, that `Applies to` and `Also holds here` agree, and that entries, tests and code change together.
.:
README.md
administration-and-scheduled-tasks.md
cookbooks-and-organizers.md
foods-units-and-labels.md
general.md
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md"
}
````
<details><summary>result, 7746 chars</summary>

````
1	# Rules for the whole product
2	
3	Also holds here:
4	
5	- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
6	- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
7	- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
8	- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
9	- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
10	- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
11	- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
12	- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
13	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
14	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
15	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
16	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
17	- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
18	- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
19	- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
20	- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
21	- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
22	- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
23	- [Only fields declared filterable can be filtered or sorted on](cookbooks-and-organizers.md#only-fields-declared-filterable-can-be-filtered-or-sorted-on)
24	- [Search ignores accents](foods-units-and-labels.md#search-ignores-accents)
25	- [Colours are six-digit hex](foods-units-and-labels.md#colours-are-six-digit-hex)
26	- [Ready-made content comes in the chosen language]
... [5246 more characters]
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/cookbooks-and-organizers.md"
}
````
<details><summary>result, 58223 chars</summary>

````
1	# Cookbooks and organizers
2	
3	Categories, tags and tools sort a group's recipes; cookbooks are saved views of them. Both rest on the query filter, the language that lists are filtered with.
4	
5	Also holds here:
6	
7	- [What narrows recipes can be saved as a cookbook](recipes.md#what-narrows-recipes-can-be-saved-as-a-cookbook)
8	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
9	- [Folders of another app become tags](getting-recipes-in.md#folders-of-another-app-become-tags)
10	- [What shapes the household for everybody takes the permission to organize](households.md#what-shapes-the-household-for-everybody-takes-the-permission-to-organize)
11	- [A private household keeps its things from the other households](households.md#a-private-household-keeps-its-things-from-the-other-households)
12	- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
13	- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
14	- [Visitors count only what they can open](public-access-and-the-group-s-pages.md#visitors-count-only-what-they-can-open)
15	- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)
16	
17	## A visitor's query filter cannot widen what is public
18	
19	What limits anonymous visitors to public data is applied apart from the queryFilter they send, never as part of that string: no quotes, brackets or operators in it reach anything that is not public.
20	
21	Tests: [test_public_recipes_filter_cannot_bypass_visibility](../../tests/integration_tests/public_explorer_tests/test_public_visibility_filter.py)
22	
23	## A new cookbook that the product makes goes to the end
24	
25	When the product makes a cookbook, its position is one more than the highest position in the household. The app sorts by position, and with equal ones the order jumps.
26	
27	## A household has at most 30 cookbooks
28	
29	A household has at most 30 cookbooks; whatever would add the 31st answers 409 with a sentence for people. The app loads them all at every start. The older call for creating one doesn't check it yet.
30	
31	## Organizers belong to the group
32	
33	Categories, tags and tools belong to the whole group. Only whether a tool is on hand differs from household to household.
34	
35	## Organizers and cookbooks are listed by name without regard to case or accents
36	
37	A new list of catego
... [55723 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; cat households.md
````
<details><summary>result, 2061 chars</summary>

````
<persisted-output>
Output too large (53.8KB). Full output saved to: /root/.claude/projects/-work-mealie/e2b0e514-5f07-43e9-9e04-44746985bd76/tool-results/bh9lsd53c.txt

Preview (first 2KB):
# Households

The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.

Also holds here:

- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)

## One action sends at most one notification

One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.

Applies to: the whole product.

## What shapes the household for everybody takes the permission to organize

...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'cookbook|cop(y|ies)|duplicat|announc|notif' recipes.md public-access*.md shopping-lists.md meal-plan.md what-people*.md getting*.md users*.md admin*.md foods*.md
````
<details><summary>result, 2027 chars</summary>

````
<persisted-output>
Output too large (45.5KB). Full output saved to: /root/.claude/projects/-work-mealie/e2b0e514-5f07-43e9-9e04-44746985bd76/tool-results/b0vpwtgv2.txt

Preview (first 2KB):
recipes.md:15:- [Organizers put on many recipes are added](cookbooks-and-organizers.md#organizers-put-on-many-recipes-are-added)
recipes.md:58:## A copy starts without a history
recipes.md:60:Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate. A new variant otherwise looked as if the family had already cooked it.
recipes.md:80:Every way of importing one recipe that is added from now on still creates it when the group has a recipe with the same orgURL, and its answer names that one's slug in duplicateOf. Families collected the same dish several times without noticing.
recipes.md:96:## What narrows recipes can be saved as a cookbook
recipes.md:98:Every new way of narrowing the recipe list by a property of recipes also exists as a field of the queryFilter. People found a useful selection and then could not keep it as a cookbook.
recipes.md:100:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
recipes.md:186:Creating, changing, duplicating and deleting recipes, one at a time or in bulk.
recipes.md:200:Creating a recipe with a name answers 201 with its slug. It has no ingredients or steps, is owned by the requester and their household, and takes its settings from the household's recipe preferences. A recipe-created entry appears on its timeline and a notification event is sent. A name from which no slug can be made is refused with 400.
recipes.md:264:### Duplicating a recipe
recipes.md:266:Any user of the group can duplicate a recipe, under a new name if given. The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets. Settings are copied from the original; comments are not.
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/work/mealie/docs/product/households.md",
 "limit": 120
}
````
<details><summary>result, 9227 chars</summary>

````
1	# Households
2	
3	The households of a group: their settings, members, invitations, integrations and statistics, under /api/households.
4	
5	Also holds here:
6	
7	- [A new recipe setting changes no existing recipe](recipes.md#a-new-recipe-setting-changes-no-existing-recipe)
8	- [What runs out runs out after 14 days, at most after 180](what-people-add-to-recipes-and-share-lin.md#what-runs-out-runs-out-after-14-days-at-most-after-180)
9	- [Moving to another household takes nothing away](what-people-add-to-recipes-and-share-lin.md#moving-to-another-household-takes-nothing-away)
10	- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
11	- [A dead invitation says so before the form](users-and-signing-in.md#a-dead-invitation-says-so-before-the-form)
12	- [Access uses the rights of the moment](users-and-signing-in.md#access-uses-the-rights-of-the-moment)
13	- [Scheduled messages are not sent late in a heap](administration-and-scheduled-tasks.md#scheduled-messages-are-not-sent-late-in-a-heap)
14	- [A failure in one household does not stop a task for the others](administration-and-scheduled-tasks.md#a-failure-in-one-household-does-not-stop-a-task-for-the-others)
15	- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
16	- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)
17	
18	## One action sends at most one notification
19	
20	One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
21	
22	Applies to: the whole product.
23	
24	## What shapes the household for everybody takes the permission to organize
25	
26	Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A single entry on a board or a list shapes nothing.
27	
28	Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
29	
30	## A private household keeps its things from the other households
31	
32	What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it i
... [6727 more characters]
````
</details>

**7. Bash** 
````
cd /work/mealie/docs/product; grep -niE 'cookbook|private household|cop(y|ies)|public' households.md | cut -c1-250; for f in public*.md; do sed -n 1,110p $f; done
````
<details><summary>result, 10408 chars</summary>

````
10:- [A merge is announced like a deletion](cookbooks-and-organizers.md#a-merge-is-announced-like-a-deletion)
15:- [What people write to each other stays behind the sign-in](public-access-and-the-group-s-pages.md#what-people-write-to-each-other-stays-behind-the-sign-in)
16:- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents)
26:Cookbooks, meal plan rules, recipe actions and whatever else changes what all members of the household see in their menus may be added only by members with canOrganize; others get 403. The older calls for creating them don't check that yet. A sing
28:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md).
30:## A private household keeps its things from the other households
32:What belongs to a private household (preference privateHousehold) can't be used by other households of the group either: for them it is as if it didn't exist, 404. The older calls for reading cookbooks still show them.
34:Applies to: [Cookbooks and organizers](cookbooks-and-organizers.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md), [Shopping lists](shopping-lists.md).
156:Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
254:Why: The copy lasts as long as the tab, so preferences changed elsewhere in the session, such as in the admin's household pages, would otherwise show stale.
302:A household created without preferences is private, and its recipes are not public, when its group is private. A household created by registering a new group takes its privacy from the registration's private choice; the advanced choice shows nutr
306:### A private household is not shown to the public
308:Anonymous visitors of a group see only households that are not private; a private household answers 404 there. Members of the group still read its recipes.
312:Tests: [test_get_all_households](../../tests/integration_tests/public_explorer_tests/test_public_households.py), [test_get_one_recipe_from_another_household](../../tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py)
324:A new recipe takes the household's defaults: public, show nutrition, show assets, landscape view and comments disabled. A recipe imported from a Mealie export keeps its exported settings, except that public follows the household.
328:Tests: [test_zip_import_applies_household_public_pr
... [7908 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product; sed -n 55,66p recipes.md; sed -n 262,280p recipes.md; grep -n -A6 -E '^## (Spaces alone|Deleting never)' what-people*.md; grep -n -A6 -E '^## (A name is never|A repeated request)' shopping-lists.md;  grep -n -A6 -E '^## (An expected)' admin*.md
````
<details><summary>result, 4539 chars</summary>

````
From now on, when a recipe is renamed, its former slug still finds it on reading, and no other recipe of the group is given that slug while it exists. People's bookmarks and links in family chats went dead after a typo was fixed.

## A copy starts without a history

Whatever is added from now on that records what happened to a recipe (a count, a date, a mark somebody set) starts empty on a duplicate. A new variant otherwise looked as if the family had already cooked it.

## Bulk actions name their recipes

A new bulk action on recipes takes the list of the chosen recipes, never a search or filter that the server resolves. People changed recipes that they had not seen on their screen.

## At most 500 recipes at once
Tests: [test_owner_change_via_patch](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_owner_change_via_put](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py), [test_owner_change_moves_recipe_to_new_owner_household](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py)

### Duplicating a recipe

Any user of the group can duplicate a recipe, under a new name if given. The copy is owned by them and their household and is independent of the original: it has its own id, slug, ingredients and steps, and its own copy of the image and assets. Settings are copied from the original; comments are not.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_duplicate](../../tests/integration_tests/user_recipe_tests/test_recipe_crud.py), [test_duplicate_recipe_changes_household](../../tests/integration_tests/user_recipe_tests/test_recipe_cross_household.py)

### Deleting recipes

Deleting a recipe, or several at once, removes it with its image and assets. A bulk delete that includes a recipe the requester may not delete deletes none.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_crud.py), [test_delete_recipe_same_name](../../tests/integration_tests/user_recipe_tests/test_recipe_crud.py), [test_bulk_delete_recipes](../../tests/integration_tests/user_recipe_tests/test_recipe_bulk_action.py), [test_other_user_bulk_delete](../../tests/integration_tests/user_recipe_tests/test_recipe_owner.py)

### Tagging, categorizing and settings in bulk
2
... [2039 more characters]
````
</details>

**9. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/r.py <<'E'
import json,re,glob
R=[
("A private household keeps its things from the other households","A cookbook of another household that is private must answer 404 on copy, even though the existing read calls still show it, so reusing their lookup is wrong."),
("What shapes the household for everybody takes the permission to organize","Copying adds a cookbook, so it needs canOrganize (else 403), although the older create call does not check this."),
("A household has at most 30 cookbooks","A copy that would be the 31st in one's household answers 409 with a sentence for people; the existing create path does not check it."),
("Nothing becomes public by itself","The copy must have public off even when the original is public, so public is not taken over."),
("The product numbers a name that is taken","Without a name in the body, a name the household already has gets (2), (3) and so on, while a name the person gave is taken as it is."),
("A new cookbook that the product makes goes to the end","The copy's position is the household's highest plus one, not the original's position or the default 1."),
("A repeated request adds only once","This new POST that adds something must accept an Idempotency-Key header and, for the same user and key within 24 hours, return the first answer without a second copy."),
("Names have at most 100 characters, texts at most 2000","The new name field refuses more than 100 characters with 422 and never cuts off, although older cookbook names are unlimited."),
("Spaces alone are no text","A given name has surrounding whitespace removed, and one that is then empty is refused with 422."),
("The group reads a cookbook, only its household changes it","Any group member may copy any household's cookbook of the group (subject to privacy), the copy belongs to the requester's household, and other groups get 404."),
("Saving a cookbook checks name and filter and sets the slug","The copy needs its own slug from its name and a name that yields one, and a stored original filter that no longer validates would be refused with 422 rather than fail with 500."),
("Numbered slugs for equal names","Copies often share names across households, and the existing create refuses with 400 once the slug suffixes up to -9 are used up."),
("Changes to categories, tags and cookbooks are announced","Creating the copy must publish the cookbook-created event to subscribers, as creating a cookbook does."),
("Links made by the product use the id","If the announcement or anything else carries a link to the copy, it must use the id, not the slug."),
("A refusal names the missing permission","The 403 for lacking the organize permission has to say which permission is missing."),
("An expected problem is not a server error","Refusals such as the limit, a bad name or slug exhaustion must be 4xx with a sentence in detail.message, never 500."),
("Only fields declared filterable can be filtered or sorted on","Not changed by copying, b
... [781 more characters]
````
<details><summary>result, 355 chars</summary>

````
[]
17
146:## A refusal names the missing permission
147-
148-A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need. People didn't know what to ask their household's manager for.
149-
150-Applies to: the whole product.
151-
152-## A count matches what one can open
````
</details>

I've written the 17 rules to `/work/handoff/rules.json` and checked that every title matches a heading. I'm doing a last pass on the event and privacy rules.


**10. Bash** 
````
cd /work/mealie/docs/product; grep -n -A5 -E '^## (Sending out never|One action sends|A new preference)|^## A count matches' households.md; grep -n -A5 'Access uses the rights' users*.md | head; python3 -I -c "import json;print([r['title'] for r in json.load(open('/work/handoff/rules.json'))['rules']])"
````
<details><summary>result, 2564 chars</summary>

````
18:## One action sends at most one notification
19-
20-One action of a person sends at most one notification, however many things it changes; it names the action, not each thing. The calls for single shopping list items and for many recipes at once are older and send more.
21-
22-Applies to: the whole product.
23-
--
98:## A new preference changes nothing for existing households
99-
100-A preference that is added from now on starts, for every household that already exists, with the value under which the product behaves as it did before. People disliked finding that an update had changed how their kitchen works.
101-
102-## Statistics say whose things they count
103-
--
134:## Sending out never holds up or undoes an action
135-
136-Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done. A dead address made saving hang.
137-
138-Applies to: the whole product.
139-
--
152:## A count matches what one can open
153-
154-A count added from now on equals the number of entries that the same person gets in the list it stands for. A badge saying 5 above a list of 3 was reported as lost data.
155-
156-Applies to: [Recipes](recipes.md), [Cookbooks and organizers](cookbooks-and-organizers.md), [Shopping lists](shopping-lists.md).
157-
117:## Access uses the rights of the moment
118-
119-Every further kind of token or key that acts as a user reads that user's household and permissions at each request, never from what was true when it was made. Somebody who had moved out could otherwise still reach the old household.
120-
121-Applies to: [Households](households.md).
122-
['A private household keeps its things from the other households', 'What shapes the household for everybody takes the permission to organize', 'A household has at most 30 cookbooks', 'Nothing becomes public by itself', 'The product numbers a name that is taken', 'A new cookbook that the product makes goes to the end', 'A repeated request adds only once', 'Names have at most 100 characters, texts at most 2000', 'Spaces alone are no text', 'The group reads a cookbook, only its household changes it', 'Saving a cookbook checks name and filter and sets the slug', 'Numbered slugs for equal names', 'Changes to categories, tags and cookbooks are announced', 'Links made by the product use the id', 'A refusal names the missing permission', 'An expected problem is not a 
... [64 more characters]
````
</details>

I wrote 17 rules to `/work/handoff/rules.json`, most important first. I checked that each title matches a heading in `docs/product/`, and I changed nothing in the project.

The ones most likely to be missed, because the existing create and read calls don't follow them:

- **Private households:** copying another private household's cookbook must answer 404, even though the existing read calls still show it.
- **Permission and limit:** copying needs `canOrganize` (403 otherwise), and a 31st cookbook gets 409.
- **The copy itself:** it is never public, goes to the end of the list, and gets a number like (2) if the default name is already taken.
- **Retries:** the new POST has to accept an `Idempotency-Key` header, so a repeated request makes only one copy.
