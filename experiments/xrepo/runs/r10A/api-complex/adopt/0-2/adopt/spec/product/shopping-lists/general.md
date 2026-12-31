# Shopping lists

## Goals

As a household I want to keep shared lists of what to buy, so that whoever goes shopping knows what is needed.

As a cook I want to put the ingredients of recipes on a list, so that I don't have to copy and add them up by hand.

## Rules

### A list is shared by its household

Every member of a household can see, change and delete all its lists and their items, whoever owns a list.
Other households can't see or change them, also within the same group.

### A list belongs to the household of its owner

Whoever creates a list owns it.
A member can hand it to another member of the same household, not to anyone else.
If the owner moves to another household, the list moves with them.
If the owner's account is deleted, their lists are deleted with their items.

### Notifications tell about changes

A household's notifications can subscribe to lists being created, changed and deleted.
Adding, editing and removing items counts as changing the list, also when the daily tidying removes them.
Webhooks are not told about shopping lists.

### A list shows when its items last changed

Adding, editing or removing an item renews the time at which its list was last changed.

### Other programs can store their own values

Lists and items can carry extra named values, which the product stores and hands back without using them.
