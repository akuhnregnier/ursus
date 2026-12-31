# Items

## Rules

### Matching items are combined

Two items match if they have the same food, or both have no food and exactly the same note.
Their units also have to be the same, or both units have a standard measure and the two can be converted.
An item that is added or saved is combined with a matching item on the list that is not checked off, and the request's own items for one list are combined with each other.
Items already checked off are never joined, and an item that is being checked off does not join another.
The amounts are added, and different notes are joined.
When a new or saved item joins one that is already on the list, that one keeps its place and label.
If both carry extra data, the joining item wins for a key that both have.

### Converted amounts use the larger unit from one upwards

When a new or saved item joins one on the list and both units have a standard measure, the sum is shown in the larger of the two units if it is at least one there, and else in the smaller one.
An ounce that meets a volume counts as a fluid ounce.

### A new item without label and food gets a guessed label

The server compares the item's text with the names and aliases of the group's foods and takes the label of a close enough match.
This happens only when the item is new, not when it is combined or changed.

### An item without its own label shows the label of its food

### Saving an item replaces it

What the request leaves out goes back to its default: amount one, not checked off, first position, and no note, food, unit, label or extra data.
The recipes that the item came from are the exception: they stay unless the request names them.
If one request names the same item twice, only the first counts.

### The answer to an item change says what happened

Adding and saving items answer with the items that were added, changed and removed, because combining can change more than what was sent.
A program may choose the id of a new item, which is kept unless the item is combined with another.

### Only the newest hundred checked items of a list are kept

Once a day, each list loses its checked items beyond the hundred that changed last.
Items that are not checked off stay.
