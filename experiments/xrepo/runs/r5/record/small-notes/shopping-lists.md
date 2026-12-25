# Shopping lists

A household keeps shopping lists of items, fills them by hand or from recipes, checks items off and orders them by label. The API is under /api/households/shopping.

## A list belongs to the household of its owner, and its items with it

A list belongs to the user who owns it, and through that user to a household; its items belong to that household through the list. Creating a list makes the requester its owner. The owner can only be changed to another member of the same household. Every member of the household may use all of its lists and items. Items are only added or moved to lists of the household.

## A shopping list as a whole belongs to whoever made it

Every member of the household may add, check, change and delete single items of a shopping list. What is done to the list as a whole may only be done by whoever made the list or may manage the household; anybody else gets 403. The older calls for renaming and deleting a list don't check that yet.

## Checked items stay as they are and remember their recipes

A checked item keeps its record of the recipes it came from but no longer counts for them: it does not keep a recipe shown on the list, and adding or removing recipes does not change it. Unchecking it counts it again.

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
