# Items

## Goals

A user wants to keep a list of their own entries, as the first example of data that belongs to an account.

## Rules

### An item has a title and optionally a description

The title has 1 to 255 characters, the description at most 255.

### An item belongs to whoever created it

The owner can't be changed.

### The list of items depends on who asks

An ordinary user's list holds only their own items.
An administrator's list holds everybody's items and says how many exist.

### Only the owner or an administrator may change or delete an item

A change touches only the fields that are sent.
Deleting is final.
