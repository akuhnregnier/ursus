# Items

## Goals

- As a user I want to keep a list of my own items, so that I have them at hand.

## Rules

### An item has a title and optionally a description

The title has 1 to 255 characters, the description at most 255.

### Every signed-in user can create items

The creator is the owner, and the owner of an item can't be changed.

### Owners and superusers work with an item

The owner of an item and every superuser can read, change and delete it.
Somebody else who tries to change or delete it is refused.
A change keeps what it doesn't mention.
A deleted item is gone for good.

### The list shows own items, and all items to a superuser

It comes in pages, 100 at a time unless asked otherwise.
Items that have a creation time are listed newest first among each other.
For a superuser it says how many items there are in all.
