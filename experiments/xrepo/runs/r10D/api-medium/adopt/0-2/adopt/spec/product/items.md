# Items

## Goals

- As a user I want to keep a list of my own items, so that I can come back to them and keep them up to date.

## Rules

### Items need a sign-in

Nobody can list, view, create, change or delete items without signing in.

### An item has a title and may have a description

The title has 1 to 255 characters, the description at most 255.

### A new item belongs to whoever creates it

### Users list their own items, admins list all

The list of a user who is not an admin holds only their own items.
The list of an admin holds everybody's items and says how many there are in total.

### Only the owner or an admin changes or deletes an item

A change replaces only what was sent.
A deleted item is gone for good.
