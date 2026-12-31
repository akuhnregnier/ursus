# Items

## Goals

As a user, I want to keep my own items, so that I find them again and nobody else changes them.

## Rules

### An item has a title and may have a description

The title has 1 to 255 characters, the description at most 255.

### An item belongs to whoever created it

The owner stays the same, also when a superuser changes the item.

### Only the owner or a superuser changes or deletes an item

A change touches only what is sent, and the description can be emptied.
A deleted item is gone for good.

### The list of items holds one's own

A user's list holds only their own items, a superuser's holds everybody's.
Among items whose time of creation is recorded, the newest comes first.
The list gives 100 items unless another number is asked for, and can start further down.
For a superuser it also tells how many items there are in all.
