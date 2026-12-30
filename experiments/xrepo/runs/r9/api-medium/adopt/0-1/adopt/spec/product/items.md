# Items

An item is the example record of the product: a title and an optional description that belong to one account.

## Goals

As a user I want to keep my own list of items, so that I find and maintain what I wrote down.

## Rules

### An item has a title and an optional description

The title has 1 to 255 characters and the description at most 255.

### Whoever creates an item owns it

Nobody can create an item for somebody else or hand it to another account.
Each item records when it was created.

### The list shows own items, and all of them to administrators

The newest items come first.
It returns 100 items unless another number or a starting point is asked for.
It comes with a total number of items.

### Only the owner or an administrator changes or deletes an item

What a change doesn't mention stays as it is.
Deleting is permanent.
