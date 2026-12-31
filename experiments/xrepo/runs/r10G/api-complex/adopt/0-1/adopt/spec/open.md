# Open questions

## A household shares its shopping lists: reaching into another household

Somebody who knows the ids can put a label into another household's label order, or move another household's note of an item's recipe to an own item.
This was read in the code and not tried.
Is this a fault? If yes: "Members of other households cannot see or change anything of a household's lists."
If no: say what they may change.

## Matching items are combined: units within one recipe

A recipe that names the same food twice in convertible units (1 cup and 2 tablespoons of flour) puts the plain sum on the list (3 cups).
The same happens when a program adds a whole recipe and a line of the outer recipe follows the inner recipe that has the same food.
Is this a fault? If yes: "Amounts in different units are converted before they are added, also within one recipe."
If no: "The lines of one recipe are added without conversion."

## A household shares its shopping lists: foods, units and labels of other groups

An item, or a list's label order, can be given the id of another group's food, unit or label, and then shows it.
Should that be refused? If yes: "Items and lists use only foods, units and labels of their own group."
If no: "Items may use foods, units and labels of any group."

## A recipe can be taken off a list: inner recipes

Taking a recipe off leaves the ingredients of its inner recipes on the list.
A recipe made only of inner recipes, added by a program, also leaves the overview at the next change of the list.
Should both follow the outer recipe? If yes: "Inner recipes come and go with the recipe that was added."
If no: "Ingredients of inner recipes stay when the recipe is taken off."

## A recipe can be taken off a list: food on hand

Taking a recipe off skips every item whose food is on hand, also one that was added on purpose by choosing ingredients.
Should it be reduced too? If yes: "Taking a recipe off reduces all its items that are not checked off."
If no: "Items with food on hand stay when a recipe is taken off."

## Saving an item replaces it: items that are gone

Saving an item that was deleted meanwhile adds its amount to a matching item, or else does nothing and reports success.
Deleting an unknown item also reports success.
Should saving be refused? If yes: "Saving an item that does not exist is refused and changes nothing."
If no: "Saving a deleted item adds it to a matching item, if there is one."

## Matching items are combined: negative amounts

A negative amount alone is not added, and saving one removes the item.
Combined with another item it lowers that item, even below zero.
What is meant? Either "An item whose amount falls below zero is removed."
or "Amounts below zero are allowed when items are combined."

## A list shows which recipes are on it: moved items

Moving the last item of a recipe to another list leaves the recipe shown on the old list.
The old list's time of last change does not move, and no change of the old list is announced.
Is this a fault? If yes: "Moving an item counts as removing it from the old list."
If no: "A moved item leaves the old list's overview and time as they are."

## Lists and items carry extra data: combining

If the item on the list has no extra data, the extra data of the item that joins it is lost.
Should it be kept? If yes: "Combined items keep the extra data of both."
If no: "Extra data is only added to an item that already has some."

## A recipe can be taken off a list: items that were also typed in

"Salt" typed in without an amount and then combined with a recipe's "salt" disappears when the recipe is taken off.
Should it stay? If yes: "An item that was also added by hand stays when a recipe is taken off."
If no: "An item without an amount goes with its last recipe, however it was added."

## Matching items are combined: items for different lists

One request that adds or saves matching items for two lists makes one item of them, on the list named first.
Is this a fault? If yes: "Items for different lists are never combined."
If no: "Matching items of one request are combined onto the list named first, also when they name different lists."

## A recipe inside a recipe: two recipes that share it

In the web app, adding two recipes at once that use the same inner recipe adds the inner recipe for only one of them.
Is this a fault? If yes: "An inner recipe is added as often as all added recipes use it together."
If no: "An inner recipe that several added recipes share is added for one of them."

## A recipe inside a recipe: how the list shows it

The web app puts the inner recipe on the list as a recipe of its own, which can be taken off by itself.
A program that adds the whole outer recipe gets only the outer one listed.
Which is meant? Either "An inner recipe is listed as a recipe of its own."
or "Only the recipe that was added is listed."

## A recipe can be taken off a list: a food that both recipes have

A program adds a whole recipe, and an outer line follows an inner recipe that has the same food.
The outer amount is then noted for the inner recipe, so taking the outer recipe off leaves it on the list.
Is this a fault? If yes: "Each recipe's amount is noted for that recipe."
If no: "An outer amount can count as the inner recipe's."

## A list moves with its owner within the group: another group

When an admin moves the owner to another group, nobody sees the list any more.
Is this a fault? If yes, say what happens to it: it moves along, or stays with the old household.
If no: "A list of an owner who moved to another group is out of reach."

## Goals, constraint and reason: are these right?

These are read from the documentation or guessed: the two goals of the shopping lists (the wish to share them with the household is a guess),
that SQLite and PostgreSQL both have to stay supported (from the project instructions),
and that rows are deleted one by one because of PostgreSQL (from a code comment; it may no longer be true).
Yes: these stand as written. No: say what to change.
