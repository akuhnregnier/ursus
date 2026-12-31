# Items

## Rules

### An item is a text or a food, with a quantity and a unit

The quantity is 1 if none is given.
It may be 0.
A new item below zero that matches no other item is not added, and an item changed to below zero that matches none is removed.

### Items that mean the same become one

This happens when unchecked items on the same list are added or changed, also within one request.
Two items match if they have the same food, or neither has a food and their texts are equal, and if their units are equal or can be converted into each other.
Their quantities are added up.
Units that differ are converted, and the sum is given in the larger of the two, or in the smaller one if it would be below 1 in the larger.
Differing texts are all kept.
When a new or changed item joins another one on the list, that other one keeps its place, label and other details.
Checked items are never merged.

### A change sends the whole item

What is left out falls back to its default.
Only the links to recipes are kept when they are left out.

### A new item gets a label by itself

A new item without a label may get the label of its food, or of a known food that its text closely resembles.
An item without a label of its own shows the label of its food.

### Items keep the order that the app gives them

The server stores each item's position, and a list that is opened has its items sorted by it.

### Only the 100 checked items changed last are kept

Once a day, older checked items are deleted from every list, for good.
Unchecked items are never deleted this way.
