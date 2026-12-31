# Items

## Goals

As a user I want to keep a list of my own entries, so that I find and update them later.

## Rules

### Any signed-in user can create items

An item has a title, which can't be empty, and optionally a description.
It belongs to whoever created it, and its owner can't be changed.

### A user's list holds only their own items

The list of an administrator holds everybody's items.

### An administrator's list says how many items there are in total

The number covers all items, not only those shown at once.

### Only the owner or an administrator can change or delete an item

A change leaves alone what it doesn't mention.
A deleted item is gone for good.
