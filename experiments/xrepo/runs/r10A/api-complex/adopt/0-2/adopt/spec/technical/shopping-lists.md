# Shopping lists

## Decisions

### Each item remembers what each recipe put there

For every recipe an item comes from, it keeps the quantity for one time of the recipe and the number of times.
Reason: a recipe can then be taken off again without touching what came from elsewhere.

### A list has no household of its own

It gets the household from its owner.
Reason: the household is then stored in one place only, and list and owner can't disagree.
