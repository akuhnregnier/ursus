# Open questions

## A list and its items belong to one household: label order

The rule says only the household changes its lists.
Saving a list's label order doesn't check that the list is yours: with another list's identifier, one of your label entries moves onto that list, even in another household.
If the rule holds, this has to be refused. If not, say who may do it.

## Items that mean the same become one: two lists in one request

The rule joins only items on the same list.
When one request adds or changes items of several lists, matching items are joined across lists, so an item can vanish from its list.
If the rule holds, the code has to keep the lists apart. If not, say when joining across lists is wanted.

## Items: food, unit and label of another group

Nothing is said yet. An item, or a list's label order, accepts the identifier of another group's food, unit or label, and then shows its name.
Should only your own group's be accepted (the code changes), or is this intended?

## A recipe can be taken off again: recipes inside recipes

Ingredients that came through a recipe used as an ingredient stay when the outer recipe is taken off.
A recipe made only of such recipes also leaves the list's recipes at the next item change, while its ingredients stay.
Should they count as the outer recipe's (the code changes), or stay separate (we write that down)?

## Adding a recipe: one food in two units

If one recipe names a food twice in units that convert, such as cups and pints, the bare numbers are added without converting.
Everywhere else they are converted. Should they be here too? "No" would need a reason, as the quantity is wrong.

## A recipe can be taken off again: food that is at home

Taking off a recipe skips every item whose food is at home, also one that was added on purpose or before the food was marked.
Should such items be reduced like the others (the code changes), or stay (we write that down)?

## Items: changing an item that is gone

Changing an item that was deleted meanwhile reports success. If another item matches it, its quantity is added to that one.
Should the change be refused as "not found" (the code changes), or is adding it wanted?

## An item is a text or a food: less than nothing

A negative quantity that merges into another item can leave a saved item below zero.
Should such an item be removed like other items below zero (the code changes), or kept?

## Items that mean the same become one: extra data

When two items merge, the extra data of the added one is lost if the remaining one has none.
If both have some, both are kept. Should it always be kept (the code changes)?

## Guessed goals, constraints and reasons

The two goals of shopping lists come from the feature description and are worded by me.
"It can be hosted by its users" is read from the project overview.
Both reasons marked "assumed" in the decisions on shopping lists are my guesses.
That deleting a user deletes their lists, also shared ones, is taken from the code as intended.
Confirm or correct them.
