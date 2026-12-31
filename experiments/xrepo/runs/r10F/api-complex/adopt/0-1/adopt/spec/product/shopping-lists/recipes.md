# Recipes on a list

## Rules

### The ingredients of any recipe of the group can be added

This includes recipes of other households.
Several recipes can be added at once, each a chosen number of times.
If one of them does not exist in the group, nothing is added.
Ingredients without an amount are added without one.

### Food that the household has on hand is left out

When a whole recipe is added, ingredients whose food is marked as on hand in the list's household are not added.
When the request chooses the ingredients itself, all of them are added.

### A recipe inside a recipe is added with its ingredients

The ingredient line of the inner recipe is replaced by the inner recipe's ingredients, taken as many times as the line's amount says, or once without an amount.
Adding it does not list the inner recipe as a recipe of the list.

### A list shows which recipes are on it

A recipe that was added to a list, and has own ingredients there that are not checked off, is shown with a count of how many times.
When the last item that refers to a recipe and is not checked off is checked off or deleted, the recipe leaves this overview.
Checked items remember their recipe.
Unchecking an item from a recipe's own ingredients brings the recipe back, unless that recipe is also used inside another one on the list.
Deleting a recipe takes it off all lists, and the items stay.

### A recipe can be taken off a list

It can be taken off once or several times.
Each item that is not checked off and came from one of the recipe's own ingredients, with a food not marked as on hand, loses the amount noted for that recipe, that many times at most.
An item is removed when this lowers its amount below zero, or to zero with no recipe left on it.
Checked items stay as they are.
