# Open questions

## Changing a list: should items that are not sent along be deleted?

No entry says so.
A change to a list (name, owner, extra values) that is sent without its items, or with none, deletes all items on it.
A change that sends some items leaves all of them as they are.
The web app sends the whole list to avoid the loss.

- A fault: changing a list never touches its items, and that becomes a rule.
- Intended: the rule has to warn that whoever changes a list must send its items.

## Matching items are combined: also across two lists?

The entry doesn't say that both have to be on the same list.
If one request adds or edits matching items of two lists, they become one item on one of the lists.

- A fault (likely): only items on the same list are combined.
- Intended: say that an item can end up on another list.

## Matching items are combined: the same food twice in one recipe in different units

The entry says that quantities of convertible units are added after converting.
Within one recipe that is being added, the bare numbers are added: 1 cup and 2 tablespoons become 3 cups.

- A fault: convert here as everywhere else.
- Intended: say that one recipe's own ingredients are not converted.

## A recipe can be taken off again: what about recipes used as ingredients?

The ingredients of a recipe inside the added one are linked to the inner recipe only.
Taking off the added recipe leaves them on the list, and it can leave the display while they are still to buy.

- A fault: they belong to the added recipe and go with it.
- Intended: say that they stay and have to be taken off as their own recipe.

## Groups are kept completely apart: foods, units and labels on items

The server doesn't check that the food, unit or label given for an item, or the label in a list's label order, belongs to the group.
Somebody who knows the identifier of another group's one can attach it and then see it.

- A fault: such requests are refused.
- Accepted: the rule has to name this exception.

## A recipe can be taken off again: foods that are on hand

The entry says that the unticked items are lowered.
Items whose food is on hand stay as they are, even if the recipe put them there, while the recipe's count goes down.

- A fault: lower them like all others.
- Intended: say that they stay.

## Each item remembers what each recipe put there: a recipe added again with other quantities

If a recipe was changed, or other quantities were chosen, between two additions, the item keeps only the newer quantity per time.
Taking the recipe off then removes too much or too little.

- A fault: removing all of it has to remove exactly what was added.
- Accepted: say that taking off uses the latest quantities.

## Other programs can store their own values: combining items

If the item on the list has no extra values yet, those of the item combined into it are lost.
If it has some, both are kept.

- A fault: the values of both are always kept.
- Intended: say when they are dropped.

## A list is shared by its household: moving a label order entry to a foreign list

The entry says that other households can't change a list.
Somebody can move an entry of their own list's label order onto a list of another household or group, if they know its identifier and it lacks that label.
They get an error, but the change is kept.

- A fault (likely): such a change is refused and nothing is saved.
- Intended: the rule has to name this exception.

## New items get a label by themselves: a food given only by its identifier

The entry says that the item gets the label of its food.
When another program names the food only by its identifier, the label is guessed from the item's free text instead, and can differ.

- A fault: the food's label is used.
- Intended: say that the text decides in this case.

## Goals and reasons: are these guesses right?

These are not stated as such anywhere and were inferred from the documentation and the code.

- Goal: a household keeps shared lists so that whoever shops knows what is needed.
- Goal: a cook puts recipe ingredients on a list to save copying and adding up.
- Constraint: everything has to work on SQLite and on PostgreSQL.
- Reason for remembering each recipe's share: so that it can be taken off again.
- Reason for a list having no household of its own: one place to store it.

Confirm them, or correct the ones that are wrong.
