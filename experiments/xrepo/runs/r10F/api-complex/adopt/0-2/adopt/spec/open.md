# Open questions

## Items: the same food twice in one recipe in different units

The spec would say: amounts in different units are converted before they are added.
The code does so on the list, but not between the lines of one recipe: 1 cup and 2 tablespoons of milk arrive as 3 cups.

- Fault: "Amounts follow the number of times" covers every ingredient, converted where units differ.
- Intended: it says that lines of one recipe are added up as plain numbers.

## Recipes: taking off a recipe that contains recipes

The spec would say: taking a recipe off removes what it brought.
The ingredients of recipes inside it stay on the list. A recipe made only of other recipes also vanishes from the list's recipes at the next change.

- Fault: "A recipe can be taken off again" says "by what it brought, inner recipes included", and every added recipe is named.
- Intended: it says "Ingredients of inner recipes stay and are deleted by hand".

## Lists: deleting the owner's account

The spec would say what happens to a list then.
The recipes of a deleted account pass to another member, but its shopping lists are deleted, also those the household shares.

- Fault: "A list follows its owner" says "When the account is deleted, the list passes to another member of the household".
- Intended: it says "When the account is deleted, the list and its items are deleted too".

## Recipes: taking off food that is marked as on hand

Food that was chosen one by one is added although it is on hand, but taking the recipe off leaves it on the list.

- Fault: "A recipe can be taken off again" covers all food.
- Intended: it says "Food that is on hand stays on the list".

## Other households stay out: ids from another group

Items accept the food, unit, label or recipe of another group if its id is known, and then show its name.

- Fault: the entry adds "Nothing of another group can be put on a list".
- Intended: it says "Whoever knows an id can use it on a list".

## Other households stay out: the order of labels

With the id of a foreign list, a member can move a label setting of their own onto that list.

- Fault: the first sentence adds "or change its order of labels".
- Intended: it says "The order of labels is not protected from others".

## Items: two changes in one request

One request changes item A so that it matches B, and also changes B, for example by checking it off. A is deleted and its amount is lost.

- Fault: "A merged item holds both" says it for every changed item.
- Intended: it says "The request's own version of B wins".

## Items: changing an item that is gone

A change of an item that was deleted meanwhile, say on another phone, is answered as a success.
If it matches another item, its amount is added there; else nothing happens.

- Fault: "A change replaces the item" adds "A change of an item that is gone is refused".
- Intended: it adds "A change of an item that is gone counts as adding to a matching one".

## Items: amounts below zero

A new or changed item below zero is dropped or deleted, but if it is merged, the item on the list can end up below zero.

- Fault: a new entry says "No item has an amount below zero".
- Intended: it says "A negative amount lowers the matching item, also below zero".

## Recipes: amounts that changed since a recipe was added

A recipe is added twice with different chosen amounts, or the unit of its item is changed by hand.
Taking it off then subtracts the last amounts, unconverted, so too much or too little stays.

- Fault: "A recipe can be taken off again" says "gives back exactly what was brought".
- Intended: the entry stays as it is now.

## Goals and reasons: are these guesses right?

The goals of "Shopping lists" and "Recipes on a list" lean on the user documentation. Guessed are the goals of "Lists" and "Items", and the reasons of both decisions under "Shopping lists".

- Yes: they stay as they are.
- No: write the right sentence here, and it replaces the guess.
