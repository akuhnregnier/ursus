The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] No extra permission is needed.
2. [product/shopping-lists/items.md, Rules, "A merged item holds both"] When an added item is merged, the amounts are added up and different notes are all kept.
3. [product/shopping-lists/lists.md, Rules, "A list belongs to one member"] Ownership can be handed only to a member of the household of whoever hands it over.
4. [product/shopping-lists/recipes.md, Rules, "Amounts follow the number of times"] An ingredient line of the recipe itself whose food, or note if it has no food, occurs only once in the recipe comes with its amount times the number of times the recipe is added.
5. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Checked items stay as they are.
6. [product/shopping-lists/items.md, Rules, "Matching items are merged"] Their units have to be the same, or both have a standard measure and the two measures can be converted into each other.
7. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] A recipe leaves this once a change of items leaves no unchecked item that stands for it.
8. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A label that is created later is added to every list of the group.
9. [product/shopping-lists/items.md, Rules, "Old checked items are cleared away"] Once a day the server deletes, on each list, all checked items except the 100 that were changed last.
10. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A new list starts with all labels of the group in alphabetical order.
11. [product/shopping-lists/general.md, Rules, "Other households stay out"] Members of another household, also of the same group, cannot read, rename or delete a list.
12. [product/shopping-lists/items.md, Rules, "A change replaces the item"] Only the recipes an item stands for are kept when they are left out.
13. [product/shopping-lists/recipes.md, Rules, "Food at home is left off"] If the ingredients to add are chosen one by one, all chosen ones are added.
14. [product/shopping-lists/lists.md, Rules, "A change replaces the list's details"] A change of a list states its name, owner and extra fields anew.
15. [product/shopping-lists/items.md, Rules, "A change replaces the item"] A change states the whole item: what is left out goes back to its default, such as an amount of 1 and unchecked.
16. [product/shopping-lists/recipes.md, Rules, "Recipes inside a recipe are broken up"] When one recipe is added by itself, a recipe that is used as an ingredient in it adds its own ingredients instead, at any depth.
17. [product/shopping-lists/items.md, Rules, "A new item gets a label if one can be found"] A new item keeps a label that is sent with it.
18. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] The order can be changed for each list by itself.
19. [product/shopping-lists/recipes.md, Rules, "Recipes inside a recipe are broken up"] Up to two levels down, they are multiplied by the amount it is used in, or taken once if it has none.
20. [product/shopping-lists/lists.md, Rules, "Integrations can keep their own data"] On items this holds as long as the item is not merged with another.
21. [product/shopping-lists/general.md, Rules, "Other households stay out"] They cannot read, add, change or delete its items through the list.
22. [product/shopping-lists/lists.md, Rules, "Integrations can keep their own data"] Lists and items take extra fields that other systems set and read back.
23. [product/shopping-lists/recipes.md, Rules, "Deleting a recipe keeps the shopping"] The items that a deleted recipe brought stay on the list.
24. [product/shopping-lists/general.md, Rules, "Notifiers hear about changes"] Items that are added, changed or removed on a list, by hand, by a recipe or by the daily clean-up, are announced to them as updates of that list.
25. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] Unchecking an item brings back its recipe if it had left, unless that recipe is also part of another recipe on the list.
26. [product/shopping-lists/general.md, Rules, "Items follow the group's foods, units and labels"] When two foods, units or labels are merged, items on all lists of the group move to the one that stays.
27. [product/shopping-lists/general.md, Rules, "Items follow the group's foods, units and labels"] Deleting a label takes it off the items.
28. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] An item is removed when this leaves it below zero, or with no amount and no recipe.
29. [product/shopping-lists/items.md, Rules, "A list shows when its items changed"] Adding, changing or deleting an item renews the time at which its list was last changed.
30. [product/shopping-lists/recipes.md, Rules, "Amounts follow the number of times"] The items are merged with what is on the list, as any added item.
31. [product/shopping-lists/items.md, Rules, "Matching items are merged"] Two items match if they have the same food, or both have no food and the same note.
32. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] It comes back with the highest number of times that its unchecked items know.
33. [product/shopping-lists/lists.md, Rules, "Deleting a list deletes what is on it"] Its items are gone with it.
34. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Amounts that were added by hand stay.
35. [product/shopping-lists/items.md, Rules, "Matching items are merged"] In a request for one list, an item that is added or changed is merged with an unchecked item of that list that matches it, if it is unchecked itself.
36. [product/shopping-lists/general.md, Rules, "Notifiers hear about changes"] A list that a member creates, renames or deletes is announced to the notifiers of the list's household that subscribe to it.
37. [product/shopping-lists/lists.md, Rules, "A list belongs to one member"] Whoever creates a list owns it, and the list is in the household of its owner.
38. [product/shopping-lists/items.md, Rules, "A merged item holds both"] An item that was on the list already stays, with its label and place.
39. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] Every signed-in member of a household can see, create, change and delete its lists and their items, also through apps that act for them.
40. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] A list says which recipes were added to it and how many times, for recipes that have ingredients of their own.
41. [technical/shopping-lists.md, Decisions, "Items remember what each recipe brought"] For every recipe an item stands for, it keeps the amount of one time and the number of times, apart from the item's total.
42. [technical/shopping-lists.md, Decisions, "A list has no household of its own"] Reason: the two can then never disagree.
43. [technical/general.md, Constraints, "SQLite and PostgreSQL"] The server works with either database, and a change of the stored data works on both.
44. [technical/shopping-lists.md, Decisions, "A list has no household of its own"] Its household is always the one of its owner.
45. [technical/shopping-lists.md, Decisions, "Items remember what each recipe brought"] Reason: only so can a recipe be taken off again without touching what was added otherwise.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
