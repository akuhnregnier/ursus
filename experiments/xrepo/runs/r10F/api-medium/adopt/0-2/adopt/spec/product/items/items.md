# Items

## Goals

As a user I want to keep a list of items, each with a title and a description, so that I can come back to them and change them.

## Rules

### An item has a title and may have a description

The title has 1 to 255 characters.
The description has at most 255 characters.

### A new item belongs to whoever creates it

Nobody can create an item for somebody else.

### An ordinary user's list shows their own items

An administrator's list shows everybody's items, and says how many there are in all.

### The list shows the newest first

It comes in pages of 100 unless another size is asked for.
An item from before creation times were recorded has none and comes before the others.

### Only the owner or an administrator changes or deletes an item

A change touches only what is sent, and the owner stays the same.
A deleted item is gone for good.
