# Recipes on a list

## Rules

### Any recipe of the group can be added

This includes recipes of other households in the group.

### Adding a recipe adds its ingredients

Quantities are multiplied by the number of times the recipe is added.
A recipe used as an ingredient is replaced by its own ingredients, in the quantity that is asked for.
An ingredient without a quantity is added with quantity 0.

### Food that the household has at home is left out

This holds when a whole recipe is added.
When the request names the ingredients to add, all of them are added.

### A list remembers its recipes

It shows each added recipe and how often it was added, and each item knows which recipes it came from.
When items are changed or removed, a recipe leaves the list once no unchecked item comes from its own ingredients.
Unchecking an item brings its recipe back, unless that recipe is part of another recipe on the list.

### A recipe can be taken off again

It can be taken off once or several times at once.
Its share is subtracted from the unchecked items, and checked items stay as they are.
An item goes when less than nothing is left, or nothing is left and no other recipe needs it.

### Deleting a recipe leaves its ingredients on the lists

Only the link to the recipe disappears.
