# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.

## Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds. Only reading a single item answers 404.

Applies to: Item calls.

## A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

Applies to: Item calls, Adding recipes in detail.

## Numbers are not range-checked

Quantities, positions and the number of times a recipe is added or removed have no upper or lower limit and accept fractions where they are decimal numbers. A negative value is not refused; what it does depends on the call.

Applies to: Item calls, Adding recipes in detail, Removing recipes in detail, List calls.

## Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page. They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

Applies to: List calls, Item calls.

## Extras are replaced as a whole

The extras of lists and items are free key-value pairs. A change stores exactly the pairs sent, and a change without extras removes all of them.

Applies to: List calls, Item calls.

## Calls on a list answer with the whole list

Creating and changing a list, setting its label order and adding or removing recipes all answer with the full list: its items, recipes and label order.

Applies to: List calls, Adding recipes in detail, Removing recipes in detail.

## New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place. People lost new entries in the middle of a list they had sorted.

## One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed. A very large paste once left the app hanging in the shop.

## Checking says the state it wants

Every further call that checks items takes checked as true or false and never flips the current state. Two people tapping the same item unchecked it again.

## A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there. People had to retype details that got lost on the way.

## A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet. Forgotten lists made the right one hard to find.

## A label order is sent complete

Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays. Partial updates left two labels on the same position.

## Ingredients left off are named

When a further way of putting recipes on a list adds at least one item and leaves ingredients out, its answer has skipped, with the text of each ingredient left out. People came home without something they thought was on the list.

Applies to: Recipes.

## A recipe goes on a list at most 20 times at once

Every further way of putting a recipe on a list takes a number of times above 0 and at most 20; anything else is refused with 422. A typo once filled a list with flour for a bakery.

Applies to: Recipes.

## Shopping text creates no food

Whatever turns text into shopping list items from now on uses a food only if the group already has it, and otherwise keeps the whole text as the item's note; it never creates a food. Every typo became another food in the search.

Applies to: Foods, units and labels.

## Items without a label come last

Every further view, export or print of a list grouped by label follows that list's label order and puts items without a label after all the others. Unsorted items at the top sent people back and forth through the shop.

Applies to: Foods, units and labels.

## A repeated request adds only once

Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added. Bad reception in shops doubled amounts.

Applies to: the whole product.

## A call for several things does all or nothing

Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids. Half-done changes had to be found and repaired by hand.

Applies to: the whole product.

## Times carry their time zone

Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z. Times without a zone were shown hours off.

Applies to: the whole product.

## A name is never blank

For every name or title field added from now on that is required, spaces at both ends are removed before saving, and a value that is then empty is refused with 422. Nameless entries could hardly be told apart or tapped.

Applies to: the whole product.

## Lists are offered by name, all at once

The overview and the Add to List dialog show lists sorted by name ascending, without paging.

Applies to: Shopping lists overview page, Add to List dialog for recipes.

## Only your own lists unless Show All is ticked

Wherever the web app offers lists to choose from on the overview or in the Add to List dialog, it shows only those you own until Show All is ticked. The setting is off by default, shared by both places and remembered in the browser.

Applies to: Shopping lists overview page, Add to List dialog for recipes.

## Actions on many items or a whole list ask first

Checking all, unchecking all, deleting checked items and deleting a list each need confirmation. Deleting a single item does not.

Applies to: A shopping list's page, Shopping lists overview page.

## Dragging on touch screens needs a short hold

Items and labels are dragged by a handle, and on touch screens it must be held for 250 ms before the drag starts.

Applies to: A shopping list's page.

## Item changes show before they are saved

Adding, editing, checking, reordering and deleting items change the page at once; the change is queued in the browser, per list, and sent afterwards.

Applies to: A shopping list's page, Adding and editing items in the web app, Staying in step with the server and working offline.

## Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it. Unchecking it counts it again.

Why: The record is what lets an unchecked item bring its recipe back to the list; a bought item must not keep a recipe listed or be lowered afterwards.

## A change sends the whole object

Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value. The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

Applies to: List calls, Item calls.

## Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems. Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

Applies to: Item calls, Merge rules in detail.

## Shopping list: a household's named list of items

A shopping list has an optional name, an owning user, items, the recipes that were added to it with how many times each, one position per label, and free-form extras.

## Shopping list item: one thing to buy

An item is on one list. It has a quantity, optionally a unit, a food, a note, a label, free-form extras, a checked state and a position. For each recipe it came from it records the quantity the recipe needs once and how many times it was added.

Builds on: Shopping list: a household's named list of items.

## Lists

Creating, reading, changing and deleting shopping lists.

### Creating a list sets up its label order

A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.

Follows: Shopping list: a household's named list of items.

### Reading lists

The household's lists are returned paginated, without their items. A single list is returned with its items in position order, its recipes and its label order.

Follows: Shopping list: a household's named list of items.

### Changing a list

Changing a list renames it, sets its extras or hands it to another owner. It changes neither its items nor its label order.

Follows: Shopping list: a household's named list of items.

### Deleting a list removes what is on it

Deleting a list removes it with its items, recipe records and label order. Deleting a user removes the lists they own.

Follows: Shopping list: a household's named list of items.

### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

Builds on: Shopping list item: one thing to buy.

## Items

What is on a list: adding, changing, merging, checking off and removing items.

### Items that are the same thing are one item on a list

Whatever adds or changes items merges items of one list that are the same thing instead of keeping them side by side. Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.

### Adding items

Items are added singly or in bulk. The answer says which items were created and which existing ones were updated by merging. A new item with a negative quantity is not created.

Follows: Shopping list item: one thing to buy.

Builds on: Merging adds up quantities and keeps the item already there.

### Merging adds up quantities and keeps the item already there

When items merge, the item already on the list (else the first of the request) stays. Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller. Differing notes are joined with ' | ', each once. The times of the same recipe are added up.

Follows: Shopping list item: one thing to buy.

### A new item is labelled from its food

A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately. An item without a label of its own shows the label of its food.

Follows: Shopping list item: one thing to buy.

### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked state, position and list. A changed item that now equals another unchecked item is merged into it and deleted. A negative quantity deletes the item. Recipe records that are not sent are kept; an empty list of them clears them. Of the same item twice in a request only the first counts.

Follows: Shopping list item: one thing to buy.

Builds on: Merging adds up quantities and keeps the item already there.

### Removing items

Items are deleted singly or in bulk. Ids of items outside the household are ignored.

Follows: Shopping list item: one thing to buy.

### Only the latest 100 checked items of a list are kept

A daily task deletes from each list the checked items beyond the 100 most recently changed. Unchecked items are never deleted by it.

Follows: Shopping list item: one thing to buy.

### Merging foods, units or labels carries items over

When two foods, two units or two labels of the group are merged, items using the removed one use the remaining one. A food on a list does not count as unused.

Follows: Shopping list item: one thing to buy.

## Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0. The request may name the ingredients to add. Any recipe of the group can be added; one of another group is refused with 404. The list records the recipe and adds up the times.

Follows: Shopping list item: one thing to buy.

Builds on: Adding items.

### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped. Named ingredients are added regardless.

Builds on: Adding recipes puts their ingredients on the list.

### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added. The items record the inner recipe; the list records only the recipe that was added.

Builds on: Adding recipes puts their ingredients on the list.

### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0. An item left at 0 with no other recipe, or below 0, is deleted. Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

Builds on: Adding recipes puts their ingredients on the list.

### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list. Unchecking an item brings its recipes back. Deleting a recipe removes its records from lists and items; the items stay.

Builds on: Adding recipes puts their ingredients on the list.

## Labels and their order

Items are grouped by the labels of the group; each list has its own label order.

### Each list has its own label order

The positions of the labels are set per list. Setting them changes no other list; an entry naming a different list than the one addressed is refused with 400.

Follows: Shopping list: a household's named list of items.

### Lists follow the labels of the group

A new label, also a seeded one, gets a position at the end of every list of every household in the group. Deleting a label removes its position from all lists and leaves the items without it.

Follows: Shopping list: a household's named list of items.

## Changes to lists and items are announced

Creating, changing (including its label order) and deleting a list send a shopping list event to the household's event notifiers. Changes of items send a list-updated event per list and kind of change (created, updated, deleted) that names the items.

Builds on: Shopping list: a household's named list of items.

## List calls

The calls under /lists create, page through, read, replace and delete shopping lists and set a list's label order.

### What creating a list accepts

Creating a list needs no field: the name is optional, may repeat another list's name and has no length limit. The answer is 201 with the full list.

### The list overview leaves out items

Each entry of the paged list read carries the list's name, owner, extras, recipes and label order, but no items and no item count.

### A single list comes with every item

Reading one list returns all of its items, checked and unchecked, without paging. A list that does not exist or is another household's answers 404.

### Body of a list change

Changing a list requires its id, groupId and userId in the body. The list addressed by the path is changed and keeps its group, and sending no name leaves the list unnamed.

Builds on: A change sends the whole object.

### Items sent with a list change are ignored

A list change may carry listItems, as a list that was read does, but they are not saved; recipes and label order stay as they are too.

### New owner outside the household

Naming as owner a user who does not exist or is not of the household answers 400 with 'the list owner must be a member of your household'. This is checked before the list itself is looked up.

### Deleting answers with the list

Deleting a list returns the list as it was, with its items. Deleting one that does not exist or is another household's answers 404.

### Setting positions of some labels

The label order call changes only the entries sent, found by their id; ids it does not find are ignored. It answers with the whole list and announces the list as updated.

### Positions are stored as sent

The label order call saves each position as given. It does not renumber the other entries or refuse two labels with the same position.

### Label order comes back by position

A list returns its label order sorted by position, each entry with its label's details.

## Item calls

The calls under /items read, create, change and delete items, one at a time or many in one request, across all lists of the household.

### One announcement per list and kind

A bulk request sends its item announcements separately for each list and for created, updated and deleted items. A request that changes no item sends none.

Applies to: Item calls, Adding recipes in detail, Removing recipes in detail.

### Defaults of a new item

A new item needs only shoppingListId. Quantity is 1, it is unchecked, its position is 0, the note is empty and it has no food, unit or label.

### The caller may choose an item's id

A create may carry the new item's id. A value that is not a valid UUID is dropped without an error and the server generates one.

### New items are not put at the end

The server does not assign positions: an item created without one gets 0, and reordering means sending new positions for the items concerned.

### Items across lists

The paged item read returns the items of all the household's lists, checked ones included, ordered by creation and not by position. One list's items are selected with a queryFilter on shoppingListId.

Builds on: Paged reads of lists and items.

### Bulk delete takes ids in the address

Bulk delete takes the item ids as repeated ids query parameters. Without any it deletes nothing and still reports success.

### Deleting items answers only success

Unlike creating and changing, deleting items answers with a plain success message and does not list the removed items.

### Moving leaves the old list's records

Moving an item to another list announces and re-checks only the target list. The old list keeps showing the item's recipes and its last-updated time does not move, and the target list gets no recipe entry for them.

### Changing a deleted item can add to another

A change for an item that no longer exists still takes part in merging: if it matches an unchecked item on the list, its quantity is added to that item. Without a match the call succeeds with empty arrays.

Builds on: Unknown item ids are skipped.

### Checking off keeps the place

Checking an item off changes neither its position nor its list, and it stays on the list. A checked item is never merged, so the same thing added again becomes a new item.

### Unchecking restores the recipe count

When unchecking brings a recipe back, the list's count is raised to the largest number of times any unchecked item records it, and never lowered. A recipe that was only used inside another does not get an entry of its own.

## Merge rules in detail

How two items are compared and what the surviving item takes from each when items are created or changed.

### Without a food the note must match exactly

Items without a food merge only if their notes are identical, capitals and spaces included; two such items with empty notes and fitting units merge. Items with the same food merge whatever their notes say.

### Labels do not keep items apart

Two items that are otherwise the same merge even with different labels, and the surviving item keeps its own label and position.

### Units without a standard never convert

Two different units merge only if both have a standard unit and these can be converted. Otherwise the items stay side by side, also when one has a unit and the other none.

### A negative quantity subtracts when it matches

A new or changed item with a negative quantity that matches another unchecked item is merged first, which lowers that item's quantity, possibly below zero. Only without a match is it dropped or deleted.

Builds on: Numbers are not range-checked.

### Duplicates within a request merge first

Items of one request are merged with each other before they are compared with the list. In a change request, items merged into another one of the request are deleted and listed as deleted.

### Extras on merging

If both merged items have extras they are combined, and the incoming item's value wins for a shared key. If the surviving item had none, the incoming extras are lost.

### Order of joined notes is not fixed

When notes are joined, each part appears once but the order of the parts is not guaranteed.

### The newer per-recipe quantity wins

When both merged items record the same recipe, the times are summed and the quantity for one time of the recipe is taken from the incoming item.

### Food and unit merges do not combine items

Merging two foods or two units reassigns the items but does not combine those that have become the same thing; they stay side by side until a later item change merges them.

## Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

Applies to: Adding recipes in detail, Removing recipes in detail.

### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.

### Adding a recipe answers with the list

The add call answers 200 with the updated list, not with the created and updated items; those are only announced to the household's notifiers.

### Named ingredients are taken as sent

Ingredients named in the request are added with the values sent; they are not compared with the recipe's saved ingredients. The recipe id only says which recipe they count for.

### An empty selection still records the recipe

Sending an empty list of ingredients adds no items but still puts the recipe on the list with the given number of times. Leaving the field out adds the whole recipe.

### Repeated ingredients of one recipe

Ingredients of one recipe that are the same thing become one item whose quantities are added as plain numbers, without converting between different units.

### Adding a negative number of times

The number of times may be zero or negative and is added to the list's count as it is. A negative number creates no new items but lowers matching ones.

Builds on: Numbers are not range-checked, A negative quantity subtracts when it matches.

### Older single-recipe add call

The deprecated POST /lists/{id}/recipe/{recipeId} still works: its body is optional, the number of times defaults to 1, and it behaves like the call for several recipes.

## Removing recipes in detail

POST /lists/{id}/recipe/{recipeId}/delete takes a recipe's share off the items and the list.

### Removal can merge and announce

The remaining items are saved like any item change, so items that are the same thing merge, and the updated and deleted items are announced.

Applies to: Removing recipes in detail, Merge rules in detail.

### Removing a recipe that is not there

Removing a recipe that no item and no list entry records changes nothing and answers 200 with the list.

### Removing from an unknown list fails

The remove call for a list that does not exist or is another household's answers 500, not 404.

### Checked items do not hold up the count

Removing lowers the list's count even when every item of the recipe is checked and therefore keeps its quantity and record.

### Rounding leftovers count as zero

A quantity left within a billionth of zero after a removal, as unit conversion can leave, is treated as zero.

## What is stored and derived

Which values of lists and items are saved as sent, and which the server works out when answering.

### The label is guessed only at creation

Only a newly created item gets a label looked up for it; changing an item's food or note later picks no new one.

### Matching a label by the item's text

The approximate match compares the item as displayed, quantity and unit included, with the names, plural names and aliases of the group's foods, and needs a similarity of 80 out of 100.

### Items come with a display text

Each returned item has a display text built from quantity, unit, food and note. A quantity of 0 is left out together with the unit, and the unit's abbreviation and plural forms are used as the unit is set up.

### Fractions in the display text

The quantity is shown as a fraction, such as 2 ¾, unless the item's unit is set not to use fractions, in which case it is a rounded decimal number.

### Recent activity does not reorder lists

A list's last-updated time moves with its items, but the list overview is ordered by creation unless the caller asks for another order.

## Shopping lists overview page

Signed-in users get a Shopping Lists page, reached from the sidebar, where they open, create, delete and reassign lists.

### Message when there is no list

If there is no list to show, the overview says “No Shopping Lists Found”; the Show All checkbox and the create button remain.

### A single list opens directly

When exactly one list would be shown, the overview goes straight to it. It stays on the overview if reached through the list page's All Lists button or after Show All has been toggled.

Builds on: Only your own lists unless Show All is ticked.

### Creating a list from the overview

The create button opens a dialog asking for a name. Surrounding spaces are removed and Create stays disabled while the name is empty; after a successful creation the cards are reloaded.

### Deleting a list asks first

The bin button on a list card asks “Are you sure you want to delete this item?” and deletes the list only on confirmation.

### Changing a list's owner

The person button on a card opens an Edit User dialog with a choice of the household's members, sorted by full name, with the current owner preselected. Confirming the same owner changes nothing.

### Owner and delete buttons are on every card

With Show All ticked, the overview shows the owner and delete buttons on other members' lists too; the page does not hide or disable them by permission.

Builds on: Only your own lists unless Show All is ticked.

## A shopping list's page

Each list has its own page for signed-in users, showing its unchecked items by label, its checked items, its linked recipes and actions for the whole list.

### List page header

The header has an All Lists button back to the overview, the list's name, and buttons for copying, checking all items and a menu with Reorder Labels and Manage Labels; a search button joins them on long lists.

### Nothing is shown until the list has loaded

The list page stays empty until the list has been fetched, so a list that cannot be fetched shows neither content nor an error of its own.

### Unchecked items are grouped by label

Unchecked items appear in one collapsible section per label, open at first, headed by the label name in the label's colour. Items without a label come first under “No Label”, the others follow the list's label order, and labels without items get no section.

### Same foods are kept together

Within the page, unchecked items with the same food name, or else the same note, are placed next to each other, the group taking the place of its earliest item. This stops once you reorder items by hand, until you leave the page.

### Reordering items by dragging

An item is dragged by its arrows handle within its label section. The new positions of the unchecked items are saved.

Builds on: Unchecked items are grouped by label, Same foods are kept together.

### Checked items are folded away

Checked items sit in a section below, closed by default, headed by their count and listed with the most recently changed first. Each is struck through and shows “Completed on” with the date.

### A checked item can only be unchecked on its row

A checked item's row has its checkbox but no edit button, drag handle or menu. To edit or delete it alone, you uncheck it first.

Builds on: Checked items are folded away.

### Swiping checks an item

Swiping a row sideways by at least 50 pixels, to the right (to the left in right-to-left languages), toggles its checkbox. A mostly vertical or diagonal movement scrolls instead.

### Checking off can be undone

About half a second after you check off an item, a message “Checked off …” names its food, else its note, else “Ingredient”, and offers Undo for 4 seconds.

### Deleting one item is immediate

The menu on an item's drag handle offers Edit and Delete. Delete removes the item at once, without confirmation.

### Checking all items

Check All Items asks for confirmation and then checks every unchecked item. With nothing left to check, the button opens no dialog.

### Unchecking all items

The checked section's Uncheck All Items button asks for confirmation and then unchecks every checked item, numbering them after the already unchecked ones.

Builds on: Checked items are folded away.

### Deleting checked items

The checked section's Delete Checked button asks “Are you sure you want to delete all checked items?” and removes every checked item on confirmation.

Builds on: Checked items are folded away.

### Copying the list

The list can be copied as text or as Markdown; only unchecked items are taken, section by section as shown. Text headings read “[Label]”; Markdown uses “# Label” and “- [ ] item” lines.

Builds on: Unchecked items are grouped by label.

### No heading for a wholly unlabelled list

If none of the unchecked items has a label, the copy has no “No Label” heading, only the items.

Builds on: Copying the list.

### Reorder Labels dialog

Reorder Labels shows the list's labels to be dragged into order; Save stores the order for this list and regroups the items. Closing without saving discards the changes.

### Manage Labels leaves the list

Manage Labels in the list's menu opens the group's label management page.

### Linked recipes under the list

If recipes are linked, the page shows their number and a card for each with the times it was added, a minus button that removes it once and a plus button that adds it once more. A click is ignored while an earlier one is still being processed.

### Seeing which recipes an item is for

An unchecked item that records recipes linked to the list has a fork-and-knife button that shows or hides those recipes under it.

### Keeping the screen awake

A switch at the bottom of the list page keeps the screen from sleeping while the page is open. It is shown only where the browser supports this, and the choice is remembered.

## Adding and editing items in the web app

The list page has a quick-add field for new items and an in-place editor for existing ones.

### Typed text becomes a food only on an exact match

Text that is not picked from the suggestions is linked to a food only if it equals its name, plural name or an alias; otherwise it is kept as the item's note, joined with a comma to any note entered in the options.

Why: Free text must never be silently turned into a different food.

Applies to: Adding and editing items in the web app.

### The editor works on its own copy

The form edits a copy of the item, so a reload of the list does not interrupt typing. Cancel leaves the row unchanged, but the typed values are still in the form when the same row is opened again.

Why: A refresh must not interrupt the person who is editing.

Applies to: Adding and editing items in the web app.

### Where the quick-add field sits

On small screens the add field is in a panel fixed to the bottom of the screen; on larger ones it is above the items.

### Picking a food adds it at once

Food suggestions appear once you type. With the options closed, picking one adds the item immediately; with them open it only fills in the food so other fields can be set before saving.

### Empty items are not added

Submitting with no text, food or note adds nothing. After an item is added, the field is cleared and keeps the focus for the next one.

### What a new item starts with

A new item goes after the last position on the list, is unchecked and has quantity 0 unless one is entered. It takes the chosen food's label when no label was picked.

### More options when adding

A chevron in the add field shows or hides quantity, unit, note, label and a Save button. On small screens a tap outside the panel closes them again.

Builds on: Where the quick-add field sits.

### Saving typed text as a new food

With the options open and typed text that matches no food exactly, a button “Save "…" as a new food” creates the food and adds the item with it.

Builds on: Typed text becomes a food only on an exact match, More options when adding.

### Editing an item in place

The edit button turns one row into a form for food, quantity, unit, note and label with Delete, Cancel and Save; opening another item closes the first. The cursor starts in the note for an item with a note and no food, else in the food field.

### Enter saves in the editor

Enter in the quantity or note field saves; Shift+Enter in the note starts a new line.

### Quantity cannot go below zero

The quantity field accepts numbers from 0 upwards, and an emptied field counts as 0.

### Changing the food changes the label

Choosing another food in the editor replaces the item's label with that food's label, or clears it if the food has none.

### Making a label stick to the food

When an item's label differs from its food's, a Save Label button stores the label on the food itself at once, without saving the item.

Builds on: Editing an item in place.

### New foods and units from the editor

The food and unit fields let you create a food or unit that does not exist yet and assign it to the item.

## Searching a long list

The list page can filter its items by a search text.

### No bulk actions or reordering while searching

While a search text is entered, Check All, Uncheck All, Delete Checked and dragging are disabled, because they would also affect hidden items. Copying still takes all unchecked items.

Applies to: A shopping list's page, Searching a long list.

### Search only for lists over 20 items

The search button appears only when the list has more than 20 items, checked ones included, and stays while the search field is open.

Why: A smaller list fits on a screen or two, where scrolling is as quick as searching.

Applies to: Searching a long list.

### No typo matching on shopping lists

Search on a list matches exactly, by beginning or within words, not approximately; matching items stay in their label sections and order, and the rest are hidden.

Why: The list keeps its aisle order, so a weak fuzzy match could not be told apart from a real one.

Applies to: Searching a long list.

### What search looks at

Search matches an item's food name, plural name and aliases, its note, its unit's name and abbreviation and its label's name, in checked and unchecked items.

### Search results and no results

While searching, the checked section opens and counts only matching items. If nothing matches, the page says there are no results.

### Closing search clears it

Closing the search field also clears its text, so no items stay hidden.

## Staying in step with the server and working offline

The list page reloads itself, keeps changes that are not yet saved in the browser and sends them later.

### Message when changes cannot be saved

When saving fails, the page says “Some changes couldn't be saved. They stay on this device and will be sent again.” once per run of failures.

Why: Unsaved items look saved, so the message is the only sign that they are not.

Applies to: Staying in step with the server and working offline.

### Old queued changes are dropped

If the list on the server was updated more than 5 minutes after this browser's queue was last in step, the queued changes are discarded without a message.

Why: A queue that far behind cannot be applied reliably.

Applies to: Staying in step with the server and working offline.

### The open list refreshes itself

While open, the list is reloaded every 5 seconds. This pauses after 5 minutes without user activity and while the page is busy, such as during a drag or with Reorder Labels open.

### Offline banner and limits

Offline, a banner says items can still be added, changed and removed and will sync once back online. The linked recipes and their plus and minus buttons are disabled.

Builds on: Item changes show before they are saved.

### Unsaved changes survive and are retried

Changes that fail to save stay queued in the browser and are laid over the reloaded list, then sent again while that list's page is open: deletions first, then updates, then new items.

Builds on: Item changes show before they are saved.

### One rejected item does not block the others

If the server refuses a batch of several items with a 4xx answer other than 401, 408 or 429, they are sent one at a time so that the acceptable ones are saved.

Builds on: Unsaved changes survive and are retried.

## Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

### Choosing the list

The dialog offers the lists by name. If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

Builds on: Only your own lists unless Show All is ticked.

### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once. If creation fails, “Failed to create shopping list” is shown.

### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section. A click on a row toggles it, and buttons tick or untick all.

### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks. Its ticked ingredients are added under that inner recipe, which the list then links.

### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out. The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.

Builds on: Ingredients are ticked unless on hand.
