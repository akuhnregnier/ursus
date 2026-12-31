# Items on a list

## Rules

### An item is a thing to buy

It has a quantity, and can have a unit, a food, a label and a free text.
A new item has a quantity of 1 unless another one is given.

### Matching items are combined

When items are added or edited, those that match become one, and their quantities are added.
Two items match if neither is ticked off, they have the same food, or no food and exactly the same text, and their units are the same or can be converted into each other.
Labels don't matter for this.
An item that is already on the list stays, with its place and label, and takes in the new or edited one.

### Combined items keep what both said

Different texts are all kept, separated by a bar.
Converted quantities are shown in the larger of the two units, or in the smaller one if the result would be below 1.

### Editing an item replaces it

Whoever edits an item sends all of it, and what is left out goes back to its default, for example not ticked off.
Only the links to recipes are kept if they are left out.

### An item below zero goes away

A new item with a negative quantity that matches nothing is not added.
Editing an item to a negative quantity deletes it, if it matches no other item.
An item with a quantity of zero stays.

### Items stand in the order the app gives them

Every item has a place number, which the app sets and can change.

### Ticked items are tidied away

Once a day each list keeps only its 100 most recently changed ticked items and deletes older ones.

### Merged foods, units and labels carry over

When two foods, units or labels are merged, the items that had the removed one get the remaining one.
