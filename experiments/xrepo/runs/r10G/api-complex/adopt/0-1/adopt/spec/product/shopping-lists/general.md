# Shopping lists

## Goals

As a member of a household I want shopping lists that we share and can fill from recipes, so that whoever shops sees what is needed.

As somebody who uses another list app or an automation I want to attach my own data and hear about changes, so that I can keep both in step.

## Rules

### A household shares its shopping lists

Every member of a household can see, create, change and delete its lists and their items.
No special permission is needed.
Members of other households, also in the same group, cannot see these lists and items, and cannot rename or delete the lists.
Changes that hold for the whole group, to labels, foods, units and recipes, do reach them.

### Lists and items carry extra data for other programs

A program can store its own keys with text values on a list and on an item.
It reads them back from a list, and from an item that was not combined with another.

### Changes are announced to the household

The household's enabled notifications that ask for it hear when a list is created, changed or deleted through the shopping lists.
Items that are added, changed or removed there, also through a recipe or the daily clean-up, count as a change of their list.
Receivers that take details, such as a JSON address, also learn which items were added, changed or removed.
