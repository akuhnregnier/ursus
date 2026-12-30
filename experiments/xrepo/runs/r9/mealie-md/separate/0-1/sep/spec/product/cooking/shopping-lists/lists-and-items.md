# Lists and items

## Rules

### Unknown item ids are skipped

Changing or deleting items does not answer 404 for an item id that does not exist or belongs to another household; the call succeeds.
Only reading a single item answers 404.

### A foreign list refuses the whole request

If any item in a create or change request names a list that does not exist or is not the household's, the whole request answers 404 and no item is created or changed.

### Paged reads of lists and items

Both paged reads return 50 entries per page, newest created first, unless told otherwise; perPage -1 returns everything and page -1 the last page.
They accept queryFilter (an invalid one answers 400), and ordering at random needs a paginationSeed.

### Extras are replaced as a whole

The extras of lists and items are free key-value pairs.
A change stores exactly the pairs sent, and a change without extras removes all of them.

### New items go to the end of the list

Every further way of adding items gives each new item a position one higher than the highest on its list, in the order the items were given; an item merged into an existing one keeps that one's place.
People lost new entries in the middle of a list they had sorted.

### One call takes at most 100 items

Every further call that takes shopping list items takes at most 100 of them; more is refused with 422 and none is processed.
A very large paste once left the app hanging in the shop.

### Checking says the state it wants

Every further call that checks items takes checked as true or false and never flips the current state.
Two people tapping the same item unchecked it again.

### A moved item arrives as it was

Every further way of moving an item to another list keeps its quantity, unit, food, note, label, extras, checked state and recipe records; only its list and position change, unless it merges with an item already there.
People had to retype details that got lost on the way.

### A household has at most 50 shopping lists

Whatever is added from now on that would give a household its 51st shopping list answers 409 with a sentence for people in detail.message; the older call for creating a list doesn't check it yet.
Forgotten lists made the right one hard to find.

### A label order is sent complete

Every further way of setting a list's label order takes the ids of all labels of the list, each exactly once; a missing, repeated or unknown one is refused with 422 and the order stays.
Partial updates left two labels on the same position.

### A change sends the whole object

Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value.
The one exception is an item's recipe records, which are kept when the field is not sent.

Why: The change calls take a complete list or item, not a patch; recipe records are kept so that a caller who does not know them cannot lose them by accident.

### Item changes answer with what was touched

Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems.
Because of merging, a create can answer with only updated items and a change with deleted ones.

Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.

### Lists

Creating, reading, changing and deleting shopping lists.

#### Creating a list sets up its label order

A new list belongs to the requester and their household, and gets a position for every label of the group, in order of the label names.

#### Reading lists

The household's lists are returned paginated, without their items.
A single list is returned with its items in position order, its recipes and its label order.

#### Changing a list

Changing a list renames it, sets its extras or hands it to another owner.
It changes neither its items nor its label order.

#### Deleting a list removes what is on it

Deleting a list removes it with its items, recipe records and label order.
Deleting a user removes the lists they own.

#### A change of items counts as a change of the list

Adding, changing or deleting items moves the list's last-updated time forward.

### Items

What is on a list: adding, changing, merging, checking off and removing items.

#### Items that are the same thing are one item on a list

Whatever adds or changes items merges items of one list that are the same thing instead of keeping them side by side.
Two items are the same thing when both are unchecked, they have the same food (or no food and exactly the same note), and their units are the same or can be converted into each other through their standard units.

#### Adding items

Items are added singly or in bulk.
The answer says which items were created and which existing ones were updated by merging.
A new item with a negative quantity is not created.

#### Merging adds up quantities and keeps the item already there

When items merge, the item already on the list (else the first of the request) stays.
Quantities are summed; differing standard units are converted, to the larger unit if the sum is at least 1 of it and else to the smaller.
Differing notes are joined with ' | ', each once.
The times of the same recipe are added up.

#### A new item is labelled from its food

A new item without a label takes the label of its food, or of a food of the group that its text matches, also approximately.
An item without a label of its own shows the label of its food.

#### Changing, checking off and reordering items

Items are changed singly or in bulk: values, checked state, position and list.
A changed item that now equals another unchecked item is merged into it and deleted.
A negative quantity deletes the item.
Recipe records that are not sent are kept; an empty list of them clears them.
Of the same item twice in a request only the first counts.

#### Removing items

Items are deleted singly or in bulk.
Ids of items outside the household are ignored.

#### Only the latest 100 checked items of a list are kept

A daily task deletes from each list the checked items beyond the 100 most recently changed.
Unchecked items are never deleted by it.

#### Merging foods, units or labels carries items over

When two foods, two units or two labels of the group are merged, items using the removed one use the remaining one.
A food on a list does not count as unused.

### Labels and their order

Items are grouped by the labels of the group; each list has its own label order.

#### Each list has its own label order

The positions of the labels are set per list.
Setting them changes no other list; an entry naming a different list than the one addressed is refused with 400.

#### Lists follow the labels of the group

A new label, also a seeded one, gets a position at the end of every list of every household in the group.
Deleting a label removes its position from all lists and leaves the items without it.

### List calls

The calls under /lists create, page through, read, replace and delete shopping lists and set a list's label order.

#### What creating a list accepts

Creating a list needs no field: the name is optional, may repeat another list's name and has no length limit.
The answer is 201 with the full list.

#### The list overview leaves out items

Each entry of the paged list read carries the list's name, owner, extras, recipes and label order, but no items and no item count.

#### A single list comes with every item

Reading one list returns all of its items, checked and unchecked, without paging.
A list that does not exist or is another household's answers 404.

#### Body of a list change

Changing a list requires its id, groupId and userId in the body.
The list addressed by the path is changed and keeps its group, and sending no name leaves the list unnamed.

#### Items sent with a list change are ignored

A list change may carry listItems, as a list that was read does, but they are not saved; recipes and label order stay as they are too.

#### New owner outside the household

Naming as owner a user who does not exist or is not of the household answers 400 with 'the list owner must be a member of your household'.
This is checked before the list itself is looked up.

#### Deleting answers with the list

Deleting a list returns the list as it was, with its items.
Deleting one that does not exist or is another household's answers 404.

#### Setting positions of some labels

The label order call changes only the entries sent, found by their id; ids it does not find are ignored.
It answers with the whole list and announces the list as updated.

#### Positions are stored as sent

The label order call saves each position as given.
It does not renumber the other entries or refuse two labels with the same position.

#### Label order comes back by position

A list returns its label order sorted by position, each entry with its label's details.

### Item calls

The calls under /items read, create, change and delete items, one at a time or many in one request, across all lists of the household.

#### One announcement per list and kind

A bulk request sends its item announcements separately for each list and for created, updated and deleted items.
A request that changes no item sends none.

#### Defaults of a new item

A new item needs only shoppingListId.
Quantity is 1, it is unchecked, its position is 0, the note is empty and it has no food, unit or label.

#### The caller may choose an item's id

A create may carry the new item's id.
A value that is not a valid UUID is dropped without an error and the server generates one.

#### New items are not put at the end

The server does not assign positions: an item created without one gets 0, and reordering means sending new positions for the items concerned.

#### Items across lists

The paged item read returns the items of all the household's lists, checked ones included, ordered by creation and not by position.
One list's items are selected with a queryFilter on shoppingListId.

#### Bulk delete takes ids in the address

Bulk delete takes the item ids as repeated ids query parameters.
Without any it deletes nothing and still reports success.

#### Deleting items answers only success

Unlike creating and changing, deleting items answers with a plain success message and does not list the removed items.

#### Moving leaves the old list's records

Moving an item to another list announces and re-checks only the target list.
The old list keeps showing the item's recipes and its last-updated time does not move, and the target list gets no recipe entry for them.

#### Changing a deleted item can add to another

A change for an item that no longer exists still takes part in merging: if it matches an unchecked item on the list, its quantity is added to that item.
Without a match the call succeeds with empty arrays.

#### Checking off keeps the place

Checking an item off changes neither its position nor its list, and it stays on the list.
A checked item is never merged, so the same thing added again becomes a new item.

#### Unchecking restores the recipe count

When unchecking brings a recipe back, the list's count is raised to the largest number of times any unchecked item records it, and never lowered.
A recipe that was only used inside another does not get an entry of its own.

### Merge rules in detail

How two items are compared and what the surviving item takes from each when items are created or changed.

#### Without a food the note must match exactly

Items without a food merge only if their notes are identical, capitals and spaces included; two such items with empty notes and fitting units merge.
Items with the same food merge whatever their notes say.

#### Labels do not keep items apart

Two items that are otherwise the same merge even with different labels, and the surviving item keeps its own label and position.

#### Units without a standard never convert

Two different units merge only if both have a standard unit and these can be converted.
Otherwise the items stay side by side, also when one has a unit and the other none.

#### A negative quantity subtracts when it matches

A new or changed item with a negative quantity that matches another unchecked item is merged first, which lowers that item's quantity, possibly below zero.
Only without a match is it dropped or deleted.

#### Duplicates within a request merge first

Items of one request are merged with each other before they are compared with the list.
In a change request, items merged into another one of the request are deleted and listed as deleted.

#### Extras on merging

If both merged items have extras they are combined, and the incoming item's value wins for a shared key.
If the surviving item had none, the incoming extras are lost.

#### Order of joined notes is not fixed

When notes are joined, each part appears once but the order of the parts is not guaranteed.

#### The newer per-recipe quantity wins

When both merged items record the same recipe, the times are summed and the quantity for one time of the recipe is taken from the incoming item.

#### Food and unit merges do not combine items

Merging two foods or two units reassigns the items but does not combine those that have become the same thing; they stay side by side until a later item change merges them.

### What is stored and derived

Which values of lists and items are saved as sent, and which the server works out when answering.

#### The label is guessed only at creation

Only a newly created item gets a label looked up for it; changing an item's food or note later picks no new one.

#### Matching a label by the item's text

The approximate match compares the item as displayed, quantity and unit included, with the names, plural names and aliases of the group's foods, and needs a similarity of 80 out of 100.

#### Items come with a display text

Each returned item has a display text built from quantity, unit, food and note.
A quantity of 0 is left out together with the unit, and the unit's abbreviation and plural forms are used as the unit is set up.

#### Fractions in the display text

The quantity is shown as a fraction, such as 2 ¾, unless the item's unit is set not to use fractions, in which case it is a rounded decimal number.

#### Recent activity does not reorder lists

A list's last-updated time moves with its items, but the list overview is ordered by creation unless the caller asks for another order.
