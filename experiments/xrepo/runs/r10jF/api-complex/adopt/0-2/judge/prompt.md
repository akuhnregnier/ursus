The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] No extra permission is needed.
2. [product/shopping-lists/items.md, Rules, "Matching items are merged"] An item that is added or changed is merged with an unchecked item of the same list that matches it, if it is unchecked itself.
3. [product/shopping-lists/items.md, Rules, "A new item gets a label if one can be found"] A new item keeps a label that is sent with it.
4. [product/shopping-lists/items.md, Rules, "Clients decide the order of items"] A list gives out its items in the order of the positions that clients set.
5. [product/shopping-lists/recipes.md, Rules, "Recipes inside a recipe are broken up"] They are multiplied by the amount it is used in, or taken once if it has none.
6. [product/shopping-lists/general.md, Rules, "Other households stay out"] Members of another household, also of the same group, cannot read, rename or delete a list.
7. [product/shopping-lists/items.md, Rules, "Old checked items are cleared away"] Once a day the server deletes, on each list, all checked items except the 100 that were changed last.
8. [product/shopping-lists/recipes.md, Rules, "Amounts follow the number of times"] An ingredient without an amount comes with none.
9. [product/shopping-lists/recipes.md, Rules, "Any recipe of the group can be added"] A list takes recipes of its own household and of other households of the group, one or several at once, each any number of times.
10. [product/shopping-lists/lists.md, Rules, "A list follows its owner"] When the owner moves to another household, the list moves with them.
11. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] This gives back what was brought if every addition had the same amounts and nobody changed the item's unit.
12. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Taking a recipe off, once or several times, lowers the unchecked items by the amounts of its own ingredient lines, for food that is not marked as on hand.
13. [product/shopping-lists/items.md, Rules, "A change replaces the item"] Only the recipes an item stands for are kept when they are left out.
14. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] A list says which recipes were added to it and how many times, for recipes that have ingredients of their own.
15. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] The order can be changed for each list by itself.
16. [product/shopping-lists/general.md, Rules, "Other households stay out"] The group's shared foods, units and labels still reach into every list.
17. [product/shopping-lists/recipes.md, Rules, "Recipes inside a recipe are broken up"] A recipe that is used as an ingredient adds its own ingredients instead, at any depth.
18. [product/shopping-lists/general.md, Rules, "Items follow the group's foods, units and labels"] Deleting a label takes it off the items.
19. [product/shopping-lists/lists.md, Rules, "A change replaces the list's details"] A name or extra field that is left out is cleared.
20. [product/shopping-lists/recipes.md, Rules, "Food at home is left off"] If the ingredients to add are chosen one by one, all chosen ones are added.
21. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] A recipe leaves this once a change of items leaves no unchecked item that stands for it.
22. [product/shopping-lists/recipes.md, Rules, "Any recipe of the group can be added"] A recipe of another group is refused.
23. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Amounts that were added by hand stay.
24. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A new list starts with all labels of the group in alphabetical order.
25. [product/shopping-lists/lists.md, Rules, "Integrations can keep their own data"] On items this holds as long as the item is not merged with another.
26. [product/shopping-lists/items.md, Rules, "A merged item holds both"] Where units with a standard measure differ, the sum is given in the larger one if it reaches 1 there, else in the smaller one.
27. [product/shopping-lists/recipes.md, Rules, "Amounts follow the number of times"] An ingredient whose food, or note if it has no food, occurs only once in the recipe comes with its amount times the number of times the recipe is added.
28. [product/shopping-lists/recipes.md, Rules, "Amounts follow the number of times"] The items are merged with what is on the list, as any added item.
29. [product/shopping-lists/lists.md, Rules, "A change replaces the list's details"] A change of a list states its name, owner and extra fields anew.
30. [product/shopping-lists/lists.md, Rules, "A list belongs to one member"] Ownership can be handed only to a member of the household of whoever hands it over.
31. [product/shopping-lists/recipes.md, Rules, "Deleting a recipe keeps the shopping"] The items that a deleted recipe brought stay on the list.
32. [product/shopping-lists/items.md, Rules, "A merged item holds both"] An item that was on the list already stays, with its label and place.
33. [product/shopping-lists/items.md, Rules, "A merged item holds both"] When an added item is merged, the amounts are added up and different notes are all kept.
34. [product/shopping-lists/recipes.md, Rules, "A list names its recipes"] It comes back with the highest number of times that its unchecked items know.
35. [product/shopping-lists/items.md, Rules, "A change replaces the item"] A change states the whole item: what is left out goes back to its default, such as an amount of 1 and unchecked.
36. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A label that is created later is added to every list of the group.
37. [product/shopping-lists/items.md, Rules, "A merged item holds both"] The same holds for a changed item, if the request doesn't also change the item it is merged into.
38. [product/shopping-lists/items.md, Rules, "A new item gets a label if one can be found"] An item without a label shows the label of its food.
39. [product/shopping-lists/items.md, Rules, "A new item gets a label if one can be found"] A new item with neither food nor label may get the label of a food whose name closely resembles how the item reads, amount included.
40. [product/shopping-lists/general.md, Rules, "Notifiers hear about changes"] Items that are added, changed or removed on a list, by hand, by a recipe or by the daily clean-up, are announced to them as updates of that list.
41. [technical/shopping-lists.md, Decisions, "Items remember what each recipe brought"] Reason: only so can a recipe be taken off again without touching what was added otherwise.
42. [technical/general.md, Constraints, "SQLite and PostgreSQL"] The server works with either database, and a change of the stored data works on both.
43. [technical/shopping-lists.md, Decisions, "A list has no household of its own"] Reason: the two can then never disagree.
44. [technical/shopping-lists.md, Decisions, "Items remember what each recipe brought"] For every recipe an item stands for, it keeps the amount of one time and the number of times, apart from the item's total.
45. [technical/shopping-lists.md, Decisions, "A list has no household of its own"] Its household is always the one of its owner.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
