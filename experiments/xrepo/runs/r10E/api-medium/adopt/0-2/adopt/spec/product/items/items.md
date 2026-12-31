# Items

## Goals

As a user I want to keep a list of my own items, so that I find and change them later.

## Rules

### An item has a title and optionally a description

The title has 1 to 255 characters, the description at most 255.

### Any signed-in user can create items

The creator owns the item, and the owner can't be changed.

### A user's list holds their own items

The list of an administrator holds everybody's items, and its count is the number of all of them.

### Only the owner or an administrator changes or deletes an item

A change touches only the fields that are sent.
Deleting is final.
