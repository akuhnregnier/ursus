# Items

## Goals

As a shopper I want the same thing to stand on the list once with its whole amount, so that I buy it in one go and in the right quantity.

## Rules

### Matching items are merged

In a request for one list, an item that is added or changed is merged with an unchecked item of that list that matches it, if it is unchecked itself.
Two items match if they have the same food, or both have no food and the same note.
Their units have to be the same, or both have a standard measure and the two measures can be converted into each other.

### A merged item holds both

When an added item is merged, the amounts are added up and different notes are all kept.
The same holds for a changed item, if the request doesn't also change the item it is merged into.
An item that was on the list already stays, with its label and place.
Where units with a standard measure differ, the sum is given in the larger one if it reaches 1 there, else in the smaller one.

### A new item gets a label if one can be found

A new item keeps a label that is sent with it.
An item without a label shows the label of its food.
A new item that has no label, from itself or its food, may get the label of a food whose name closely resembles how the item reads, amount included.

### A change replaces the item

A change states the whole item: what is left out goes back to its default, such as an amount of 1 and unchecked.
Only the recipes an item stands for are kept when they are left out.
If one request names the same item twice, only the first counts.

### Clients decide the order of items

A list gives out its items in the order of the positions that clients set.

### Old checked items are cleared away

Once a day the server deletes, on each list, all checked items except the 100 that were changed last.

### A list shows when its items changed

Adding, changing or deleting an item renews the time at which its list was last changed.
