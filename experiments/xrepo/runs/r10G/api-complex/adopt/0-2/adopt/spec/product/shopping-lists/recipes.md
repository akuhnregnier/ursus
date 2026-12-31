# Recipes on a list

## Goals

As a cook I want to put the ingredients of recipes on a list and take them off again when plans change, so that I don't copy them by hand.

## Rules

### Any recipe of the group can be added

A list takes recipes of its own household and of other households of the group, one or several at once, each any number of times.
Adding a recipe of another group to a list is refused.

### Amounts follow the number of times

An ingredient line of the recipe itself whose food, or note if it has no food, occurs only once in the recipe comes with its amount times the number of times the recipe is added.
An ingredient without an amount comes with none.
The items are merged with what is on the list, as any added item.

### Recipes inside a recipe are broken up

When one recipe is added by itself, a recipe that is used as an ingredient in it adds its own ingredients instead, at any depth.
Up to two levels down, they are multiplied by the amount it is used in, or taken once if it has none.

### Food at home is left off

Food that the list's household marks as on hand is not added.
If the ingredients to add are chosen one by one, all chosen ones are added.

### A list names its recipes

A list says which recipes were added to it and how many times, for recipes that have ingredients of their own.
A recipe leaves this once a change of items leaves no unchecked item that stands for it.
Unchecking an item brings back its recipe if it had left, unless that recipe is also part of another recipe on the list.
It comes back with the highest number of times that its unchecked items know.

### A recipe can be taken off again

Taking a recipe off, once or several times, lowers the unchecked items by the amounts of its own ingredient lines, for food that is not marked as on hand.
For that food, this gives back what was brought if every addition had the same amounts and nobody changed the item's unit.
Checked items stay as they are.
An item is removed when this leaves it below zero, or with no amount and no recipe.
Amounts that were added by hand stay.

### Deleting a recipe keeps the shopping

The items that a deleted recipe brought stay on the list.
