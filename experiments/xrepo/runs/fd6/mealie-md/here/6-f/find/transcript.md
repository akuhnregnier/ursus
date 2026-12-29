# 6-f / find


**1. Bash** 
````
cd /work/mealie/docs/product; cat README.md; ls -R; grep -rh '^#' . | head -300; ls -la /work/handoff
````
<details><summary>result, 16291 chars</summary>

````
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
getting-recipes-in.md
households.md
meal-plan.md
public-access-and-the-group-s-pages.md
recipes.md
shopping-lists.md
users-and-signing-in.md
what-people-add-to-recipes-and-share-lin.md
# Getting recipes in
## An imported recipe belongs to the importer, whatever the source says
## Whether an imported recipe is public follows the importing household
## Pages and images are fetched only from addresses that are safe to reach
## An uploaded archive is bounded before it is unpacked
## An imported recipe n
... [13791 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; wc -c *.md; cat general.md
````
<details><summary>result, 7895 chars</summary>

````
  1880 README.md
 48501 administration-and-scheduled-tasks.md
 54702 cookbooks-and-organizers.md
 52972 foods-units-and-labels.md
  7494 general.md
 63601 getting-recipes-in.md
 55079 households.md
 56611 meal-plan.md
 55562 public-access-and-the-group-s-pages.md
 57495 recipes.md
 54610 shopping-lists.md
 57735 users-and-signing-in.md
 55970 what-people-add-to-recipes-and-share-lin.md
622212 total
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
- [A change to several existing records is all or nothing](cookbooks-and-organizers.md#a-change-to-several-existing-records-is-all-or-nothing)
- [Only fields declared filterabl
... [5395 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; grep '^##' recipes.md
````
<details><summary>result, 6309 chars</summary>

````
## Who may change a recipe
## Only the owner or an admin deletes a recipe
## Where comments are switched off, nobody writes
## Computed servings come in halves
## Old recipes are never suggested first
## An old recipe address keeps working
## A copy starts without a history
## Bulk actions name their recipes
## At most 500 recipes at once
## An export says what it left out
## Nothing was cooked in the future
## An import says that the recipe is already there
## Headings are not things to buy
## A new recipe setting changes no existing recipe
## What narrows recipes can be saved as a cookbook
## Pages neither repeat nor skip
## Photos are stored upright and without location
## A removed file is really gone
## Visitors get a read-only view
## Viewing choices are remembered in the browser
## Adapting a recipe for reading never changes it
## The newest search or sort wins
## Unsaved edits are not dropped silently
## Pictures and new files are stored at once, the rest on Save
## Deleting a recipe, a picture or exports asks first
## Last made is kept per household, not on the recipe
## Quantities stay as written until the reader opts in
## Recipe: owned by a user and household, shared with the group
## Writing recipes
### PUT replaces the whole recipe, PATCH changes only what is sent
### Creating a recipe by name
### The slug follows the name and is numbered when taken
### Creating a recipe from a web page or pasted HTML or JSON
### Importing a recipe exported from Mealie
### Saving changes to a recipe
### Tags, categories and tools come from the recipe's group
### A recipe as an ingredient of another
### Handing a recipe to another owner
### Duplicating a recipe
### Deleting recipes
### Tagging, categorizing and settings in bulk
## Reading and finding
### Reading one recipe
### Listing recipes in pages and orders
### Searching recipes
### Narrowing the list by organizers, foods, households or cookbook
## Images, assets and exports
### Setting and removing the picture
### Attaching files to a recipe
### Exporting one recipe
### Exporting several recipes
## What a new recipe body may hold
### The server sets who owns a new recipe
### Recipe bodies are read leniently
### Durations in seconds are bounded
### Extras are kept as they were written
### cookTime is read as performTime
### Length of a step
### Numbering of a taken name
### A zip without a recipe
### Trying an address without saving
### Imports match foods and units exactly
## What an update stores
### No
... [3809 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; sed -n 1,260p recipes.md
````
<details><summary>result, 20672 chars</summary>

````
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

Also holds here:

- [A planned meal keeps its amount of food](meal-plan.md#a-planned-meal-keeps-its-amount-of-food)
- [A merged recipe stays planned](meal-plan.md#a-merged-recipe-stays-planned)
- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [A recipe that is changed outside the editor shows it in its timeline](what-people-add-to-recipes-and-share-lin.md#a-recipe-that-is-changed-outside-the-editor-shows-it-in-its-timeline)
- [A recipe made from another brings no links and no history](what-people-add-to-recipes-and-share-lin.md#a-recipe-made-from-another-brings-no-links-and-no-history)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Section headings stay headings](getting-recipes-in.md#section-headings-stay-headings)
- [Temporary files are removed when the work ends](getting-recipes-in.md#temporary-files-are-removed-when-the-work-ends)
- [Organizers put on many recipes are added](cookbooks-and-organizers.md#organizers-put-on-many-recipes-are-added)
- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
- [Vocabulary changes leave ingredient wording alone](foods-units-and-labels.md#vocabulary-changes-leave-ingredient-wording-alone)
- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
- [Ingredients left off are named](shopping-lists.md#ingredients-left-off-are-named)
- [A recipe goes on a list at most 20 times at once](shopping-lists.md#a-recipe-goes-on-a-list-at-most-20-times-at-once)
- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
- [Maintenance leaves the files of existing recipes](administration-and-scheduled-tasks.md#maintenance-leaves-the-files-of-existing-recipes)
- [Nothing becomes public by itself](public-access-and-the-group-s-pages.md#nothing-becomes-public-by-itself)
- [Opening up says how much becomes visible](public-access-and-the-group-s-pages.md#opening-up-says-how-much-becomes-visible)
- [Uploaded photos lose their hidden data](public-access-and-the-group-s-pages.md#uploaded-photos-lose-their-hidden-data)
- [Lists by name ignore case and accents](public-access-and-the-group-s-pages.md#lists-by-name-ignore-case-and-accents
... [18172 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie/docs/product; sed -n 260,520p recipes.md
````
<details><summary>result, 17887 chars</summary>

````
Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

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

Several recipes of the requester's household are tagged, categorized or given the same settings at once. Tags and categories are added to those present; new settings replace the old ones except for the lock, which each recipe keeps. If one recipe may not be changed (403) or is not found among the household's recipes (404), none is changed.

Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).

Tests: [test_bulk_actions_reject_locked_recipe_of_other_user](../../tests/integration_tests/user_recipe_tests/te
... [15387 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie/docs/product; for f in meal-plan what-people cookbooks foods households shopping administration public users getting; do for x in $f*.md; do echo "=== $x"; awk '/^##/{h=$0} /[Ss]erving|[Yy]ield|[Aa]mount|[Qq]uantit|[Ss]cal|recipe is changed|changes? a recipe|change the recipe|[Ll]ocked|recipe.*(updated|changed)|last (changed|updated)/ && !/^##/ && !/^Tests/{print h" :: "substr($0,1,260)}' $x; done; done
````
<details><summary>result, 1963 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-work-mealie/e16e58e5-1614-4ba3-8dfa-e7e1b5a4b82a/tool-results/b701b9wig.txt

Preview (start and end):
=== meal-plan.md
## A planned meal keeps its amount of food :: When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
[… 29.6KB omitted …]
### A second measurement goes into the note :: With the default parser, a further amount of the same ingredient, such as '(42g)', is put in parentheses at the start of the note.
### Only a bare known food becomes a substitution reference :: With the default parser, an alternative is linked as a substitute food only when it has no quantity, unit or note of its own and matches a food of the group; otherwise it is kept as substitution text.
### The brute force parser assumes one and scores matches :: A single word is read as a food with quantity 1. Confidence is the average of four parts, where quantity and note always count as sure and a unit or food counts as unsure when it matches none of the group's.
### The AI parser sends all lines at once and scores itself :: All lines go to the group's default provider in one request, together with the group's units. Quantity is sure only when it agrees with a simple reading of the line, and the note by the share of its words found in the line.
### Tandoor ingredients arrive as text :: Each Tandoor ingredient is stored as one note line made of amount, unit and food, not as linked units and foods; a step's name becomes the heading of its first ingredient. Working time is the cook time, and working plus waiting the total.
### The default parser depends on the language :: Why: The language model parser is trained on English recipes; in other languages it finds the amount but usually not the unit.
</persisted-output>
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/e16e58e5-1614-4ba3-8dfa-e7e1b5a4b82a/tool-results/b701b9wig.txt"
}
````
<details><summary>result, 32531 chars</summary>

````
1	=== meal-plan.md
2	## A planned meal keeps its amount of food :: When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.
3	## Changes replace the whole item :: Changing an entry or a plan rule replaces it: a field left out of the request takes its default instead of keeping the stored value. An entry changed without a meal type becomes a breakfast, without a recipe scale goes back to 1, and without an end date become
4	## Shopping from the plan uses the planned scale :: Whatever is added that puts planned meals on a shopping list takes each recipe times the recipeScale of its entry, and a recipe planned twice counts twice. It answers with the ids of the entries without a recipe in skippedEntryIds, because people assumed those
5	## A merged recipe stays planned :: Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged. Tidying up duplicates otherwise left holes in next week.
6	## The planned scale goes where the meal goes :: The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
7	## Meal plan entry: a meal on a day or in a week :: An entry has a date, a meal type, a recipe or a title (with optional text), and a recipe scale greater than 0 (default 1). The meal types, in their order, are breakfast, lunch, dinner, side, snack, drink, dessert. An entry is either a day entry (no end date) o
8	### Changing an entry; moving it places it anew :: PUT /api/households/mealplans/{id} changes an entry. If its date changes, or it turns from a day entry into a week entry or back, it is placed in the new list by meal type like a new entry. Otherwise it keeps its position, also when its meal type changes. A re
9	### Copying moves every entry by the same number of days :: POST /api/households/mealplans/copy with startDate, endDate (both included) and targetStartDate copies the household's own entries of those days so that the first day lands on targetStartDate, and answers 201 with created (entries in the usual shape) and skipp
10	### The recipe scale must be above zero :: A recipe scale of 0 or below is refused with 422. Fractions are accepted and 
... [30031 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie/docs/product; p(){ awk -v t="$2" '$0 ~ "^##+ "t {f=1;print;next} /^##/{f=0} f && !/^Tests/' $1; }
p meal-plan.md "A planned meal keeps"; p meal-plan.md "A merged recipe"; p meal-plan.md "Planned is not"; p meal-plan.md "A new field"; p meal-plan.md "A call that changes"; p meal-plan.md "A day is"; p what*.md "A recipe that is changed outside"; p what*.md "A recipe made from"; p what*.md "Times are sent"; p foods*.md "Computed amounts"; p foods*.md "Vocabulary changes"; p shopping-lists.md "A repeated request"; p shopping-lists.md "A call for several"
grep -n -i 'scale\|timeline' meal-plan.md what*.md shopping-lists.md | cut -c1-250 | head -60
````
<details><summary>result, 14687 chars</summary>

````
## A planned meal keeps its amount of food

When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned. Entries of the past stay as they are.

Applies to: [Recipes](recipes.md).

## A merged recipe stays planned

Any way of merging or replacing recipes that is added moves the meal plan entries of the recipe that goes to the one that stays, with date, meal type, position and recipeScale unchanged. Tidying up duplicates otherwise left holes in next week.

Applies to: [Recipes](recipes.md).

## Planned is not yet cooked

Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day. Dishes that were only planned, or planned for two meals, showed up as favourites.

Applies to: [Recipes](recipes.md), [What people add to recipes, and share links](what-people-add-to-recipes-and-share-lin.md).

## A new field that is left out stays as it is

When a field is added to an existing change call (PUT or PATCH), a request without that field keeps the stored value; only an explicit null or empty value clears it. Older apps wiped what they didn't know about.

Applies to: the whole product.

## A call that changes several things is all or nothing

Every new call that creates, changes or removes several things in one request does all of it or, if one part fails, none of it. Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## A day is a date without a time

Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent. Days stored as moments slipped to the day before for some people.

Applies to: the whole product.

## A recipe that is changed outside the editor shows it in its timeline

Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one timeline event to the recipe, with eventType system and the person who did it. Otherwise nobody understands why the dish came out differently.

Applies to: [Recipes](recipes.md).

## A recipe made from another brings no links and no history

Every further way of making a new recipe from an existing one gives it none of the original's share links, favourite marks or timeline events, only the event of its own creation. A copy claimed to have been cooked for years.

Applies to: [Recipes
... [12187 more characters]
````
</details>

**9. Bash** 
````
cd /work/mealie/docs/product; grep -n -A4 -i '^##.*\(remov\|record\|taking\)' shopping-lists.md | cut -c1-500; grep -n -i 'recipe.*chang\|chang.*recipe' shopping-lists.md households.md meal-plan.md general.md | cut -c1-300 | head -30
````
<details><summary>result, 9072 chars</summary>

````
235:### Deleting a list removes what is on it
236-
237-Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own.
238-
239-Follows: [Shopping list: a household's named list of items](#shopping-list-a-households-named-list-of-items).
--
297:### Removing items
298-
299-Items are deleted singly or in bulk. Ids of items outside the household are ignored.
300-
301-Follows: [Shopping list item: one thing to buy](#shopping-list-item-one-thing-to-buy).
--
351:### Removing a recipe takes its share off the items
352-
353-Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0. An item left at 0 with no other recipe, or below 0, is deleted. Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.
354-
355-Builds on: [Adding recipes puts their ingredients on the list](#adding-recipes-puts-their-ingredients-on-the-list).
--
475:### Moving leaves the old list's records
476-
477-Moving an item to another list announces and re-checks only the target list. The old list keeps showing the item's recipes and its last-updated time does not move, and the target list gets no recipe entry for them.
478-
479-### Changing a deleted item can add to another
--
557:### An empty selection still records the recipe
558-
559-Sending an empty list of ingredients adds no items but still puts the recipe on the list with the given number of times. Leaving the field out adds the whole recipe.
560-
561-### Repeated ingredients of one recipe
--
575:## Removing recipes in detail
576-
577-POST /lists/{id}/recipe/{recipeId}/delete takes a recipe's share off the items and the list.
578-
579:### Removal can merge and announce
580-
581-The remaining items are saved like any item change, so items that are the same thing merge, and the updated and deleted items are announced.
582-
583-Applies to: [Removing recipes in detail](#removing-recipes-in-detail), [Merge rules in detail](#merge-rules-in-detail).
--
585:### Removing a recipe that is not there
586-
587-Removing a recipe that no item and no list entry records changes nothing and answers 200 with the list.
588-
589:### Removing from an unknown list fails
590-
591-The remove call for a list that does not exist or is another household's answers 500, not 404.
592-
593-### Checked items 
... [6572 more characters]
````
</details>

I've read the recipe, meal plan and product-wide rules, and I'm writing the handoff file now.


**10. Bash** 
````
mkdir -p /work/handoff; cd /work/mealie/docs/product; cat > /tmp/r.py <<'EOF'
import json,glob,re
r=[
("A planned meal keeps its amount of food","Meal plan entries of this recipe dated today or later need their recipeScale divided by the factor (it must stay above zero), while past entries stay unchanged; weigh this against household isolation, since other households may have planned the recipe."),
("A recipe that is changed outside the editor shows it in its timeline","Each scaling adds exactly one timeline event to the recipe, with eventType system and the person who did it."),
("An action that finds nothing to do says so","Scaling is an action, so when there is nothing to change (no amounts, servings or yield, and presumably a factor of 1) it answers 409 with a sentence in detail.message and leaves nothing behind, rather than 200."),
("A repeated request adds only once","This new POST can raise amounts, so it must accept an Idempotency-Key header, and the same user repeating the key on the same call within 24 hours gets the first answer without scaling again."),
("Computed amounts have at most three decimal places","Scaled ingredient quantities (and other computed amounts) are rounded to three decimals before they are stored."),
("Computed servings come in halves","The new recipeServings is rounded to the nearest half with a minimum of 0.5, but 0 stays 0, and recipeYieldQuantity is not rounded to halves."),
("A call that changes several things is all or nothing","Ingredients, servings, yield, meal plan entries and the timeline event must all be saved or none of them."),
("Who may change a recipe","Owner and admin may scale; others only if the recipe is not locked and, across households, the owner's household does not lock edits, with 403 changing nothing."),
("Groups and households are isolated","A recipe of another group must not be reachable (404), and any change to meal plans has to respect the group and household boundaries."),
("Notifications go to the recipe's household","If scaling sends the recipe-updated notification, it goes to the recipe's household, not that of whoever scaled it."),
("One action sends at most one notification","Scaling changes several things (recipe, timeline, meal plan entries) but may send no more than one notification."),
("Sending out never holds up or undoes an action","A failing or slow notification must not fail or roll back the scaling."),
]
heads={l.lstrip('#').strip() for f in glob.glob('*.md') for l in open(f) if l.startswith('#')}
for t,_ in r: assert t in heads,t
json.dump({"rules":[{"title":t,"why":w} for t,w in r]},open('/work/handoff/rules.json','w'),indent=1)
print(len(r))
EOF
python3 /tmp/r.py
````
<details><summary>result, 2 chars</summary>

````
12
````
</details>

I wrote 12 rules to `/work/handoff/rules.json`, most important first, and changed nothing in the project.

The ones most likely to be missed from the request alone:

- **Planned meals:** entries from today on get their recipe scale divided by the factor, so the same amount is cooked. Past entries stay as they are.
- **Timeline:** each scaling adds one system event naming the person who did it.
- **Nothing to do:** an action with nothing to change answers 409, not 200.
- **Repeated requests:** the call must accept an `Idempotency-Key`, so a retry doesn't scale the recipe twice.
- **Rounding:** amounts get at most three decimals and servings round to halves, but the yield doesn't round to halves.

Two points are open for whoever does the work:

- **Other households' meal plans:** the planned-meals rule may mean changing other households' entries, which pulls against the rule that households are isolated. I noted the tension in the file but didn't settle it.
- **Factor of 1:** treating it as "nothing to do" (409) is my reading. The rules don't say so.

I searched the other areas by keyword and didn't read them all in full.
