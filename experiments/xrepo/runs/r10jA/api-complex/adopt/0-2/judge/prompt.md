The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Ticked items are not changed.
2. [product/shopping-lists/labels.md, Rules, "New items get a label by themselves"] An item without a food gets the label of a food whose name is close to what the item says, if there is one.
3. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] When such an item is unticked, the recipe comes back.
4. [product/shopping-lists/items.md, Rules, "An item below zero goes away"] A new item with a negative quantity that matches nothing is not added.
5. [product/shopping-lists/general.md, Rules, "Notifications tell about changes"] Webhooks are not told about shopping lists.
6. [product/shopping-lists/general.md, Rules, "A list belongs to the household of its owner"] If the owner moves to another household, the list moves with them.
7. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Taking it off once or several times lowers the quantities of the unticked items by what the recipe had put there.
8. [product/shopping-lists/general.md, Rules, "A list belongs to the household of its owner"] If the owner's account is deleted, their lists are deleted with their items.
9. [product/shopping-lists/recipes.md, Rules, "Quantities follow the number of times"] An ingredient without a quantity is added with a quantity of zero.
10. [product/shopping-lists/items.md, Rules, "An item is a thing to buy"] A new item has a quantity of 1 unless another one is given.
11. [product/shopping-lists/recipes.md, Rules, "Foods on hand are left out"] When the person chooses the ingredients themselves, all chosen ones are added.
12. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] When the last item still to buy from a recipe is ticked off or deleted, the recipe leaves this display.
13. [product/shopping-lists/general.md, Rules, "Other programs can store their own values"] Lists and items can carry extra named values, which the product stores and hands back without using them.
14. [product/shopping-lists/labels.md, Rules, "Every list has its own order of the group's labels"] A label created later is added to the end of every list in the group, and a deleted label disappears from them.
15. [product/shopping-lists/recipes.md, Rules, "Any recipe of the group can be added"] This includes recipes of other households.
16. [product/shopping-lists/items.md, Rules, "Matching items are combined"] Two items match if neither is ticked off, they have the same food, or no food and exactly the same text, and their units are the same or can be converted into each other.
17. [product/shopping-lists/general.md, Rules, "Notifications tell about changes"] Adding, editing and removing items counts as changing the list, also when the daily tidying removes them.
18. [product/shopping-lists/items.md, Rules, "Ticked items are tidied away"] Once a day each list keeps only its 100 most recently changed ticked items and deletes older ones.
19. [product/shopping-lists/items.md, Rules, "An item below zero goes away"] An item with a quantity of zero stays.
20. [product/shopping-lists/items.md, Rules, "An item below zero goes away"] Editing an item to a negative quantity deletes it, if it matches no other item.
21. [product/shopping-lists/general.md, Rules, "Notifications tell about changes"] A household's notifications can subscribe to lists being created, changed and deleted.
22. [product/shopping-lists/items.md, Rules, "An item is a thing to buy"] It has a quantity, and can have a unit, a food, a label and a free text.
23. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] A recipe that only came along inside another one does not come back on its own.
24. [product/shopping-lists/labels.md, Rules, "Every list has its own order of the group's labels"] Each list's order of labels can be changed without touching other lists.
25. [product/shopping-lists/items.md, Rules, "Combined items keep what both said"] Different texts are all kept, separated by a bar.
26. [product/shopping-lists/general.md, Rules, "A list belongs to the household of its owner"] A member can hand it to another member of the same household, not to anyone else.
27. [product/shopping-lists/items.md, Rules, "Matching items are combined"] Labels don't matter for this.
28. [product/shopping-lists/recipes.md, Rules, "Deleting a recipe keeps what is on lists"] The items stay with their quantities, and only their link to the recipe is gone.
29. [product/shopping-lists/general.md, Rules, "A list belongs to the household of its owner"] Whoever creates a list owns it.
30. [product/shopping-lists/recipes.md, Rules, "Recipes used as ingredients are taken apart"] The ingredients of such a recipe are added instead of the recipe itself, at every depth, multiplied by the quantity in which it is used.
31. [product/shopping-lists/items.md, Rules, "Editing an item replaces it"] Only the links to recipes are kept if they are left out.
32. [product/shopping-lists/general.md, Rules, "A list is shared by its household"] Other households can't see or change them, also within the same group.
33. [product/shopping-lists/items.md, Rules, "Editing an item replaces it"] Whoever edits an item sends all of it, and what is left out goes back to its default, for example not ticked off.
34. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] What was added to an item by hand stays.
35. [product/shopping-lists/items.md, Rules, "Matching items are combined"] An item that is already on the list stays, with its place and label, and takes in the new or edited one.
36. [product/shopping-lists/items.md, Rules, "Merged foods, units and labels carry over"] When two foods, units or labels are merged, the items that had the removed one get the remaining one.
37. [product/general.md, Rules, "Groups are kept completely apart"] Nobody in one group can see or change anything that belongs to another group.
38. [product/shopping-lists/general.md, Rules, "A list is shared by its household"] Every member of a household can see, change and delete all its lists and their items, whoever owns a list.
39. [product/shopping-lists/recipes.md, Rules, "Foods on hand are left out"] When a whole recipe is added, ingredients whose food the list's household has marked as on hand are skipped.
40. [product/shopping-lists/labels.md, Rules, "New items get a label by themselves"] A new item without a label gets the label of its food.
41. [technical/shopping-lists.md, Decisions, "A list has no household of its own"] It gets the household from its owner.
42. [technical/shopping-lists.md, Decisions, "Each item remembers what each recipe put there"] Reason: a recipe can then be taken off again without touching what came from elsewhere.
43. [technical/general.md, Constraints, "It runs on SQLite and on PostgreSQL"] Whoever hosts the product chooses one of the two, and everything has to work on both.
44. [technical/shopping-lists.md, Decisions, "A list has no household of its own"] Reason: the household is then stored in one place only, and list and owner can't disagree.
45. [technical/shopping-lists.md, Decisions, "Each item remembers what each recipe put there"] For every recipe an item comes from, it keeps the quantity for one time of the recipe and the number of times.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
