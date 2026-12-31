# Items

## Goals

- As a user I want to keep a list of items, so that I find and change them later.

## Rules

### An item has a title and, if wanted, a description

The title has 1 to 255 characters, the description at most 255.
The item belongs to whoever created it, and this can't be changed.

### Every signed-in user can create items

Nothing limits how many.

### A user's list shows their own items, an administrator's shows everybody's

The list comes in [pages](../general.md#lists-come-in-pages-the-newest-first).

### Only the owner and administrators change or delete an item

A change touches only what is sent; the rest stays.
Deleting is for good.
