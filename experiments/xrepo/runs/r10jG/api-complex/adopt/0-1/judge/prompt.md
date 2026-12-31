The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/shopping-lists/lists.md, Rules, "A list moves with its owner within the group"] When the owner's account is deleted, the list and its items are deleted.
2. [product/shopping-lists/recipes.md, Rules, "A recipe inside a recipe is added with its ingredients"] When a program adds the outer recipe as a whole, the inner recipe is not listed as a recipe of the list.
3. [product/shopping-lists/lists.md, Rules, "A list's time of last change moves with its items"] Changes to the list itself, such as its name or owner, move the time too.
4. [product/shopping-lists/general.md, Rules, "Changes are announced to the household"] Receivers that take details, such as a JSON address, also learn which items were added, changed or removed.
5. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] A recipe that was added to a list, and has items noted for it there that are not checked off, is shown with a count of how many times.
6. [product/shopping-lists/items.md, Rules, "A new item without label and food gets a guessed label"] This happens only when the item is new, not when it is combined or changed.
7. [product/shopping-lists/lists.md, Rules, "A list belongs to one member of the household"] Somebody outside the household cannot become the owner.
8. [product/shopping-lists/items.md, Rules, "Saving an item replaces it"] If one request names the same item twice, only the first counts.
9. [product/shopping-lists/lists.md, Rules, "A list belongs to one member of the household"] Any member of the household can make another member of the same household the owner.
10. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] When the last item that refers to a recipe and is not checked off is checked off or deleted, the recipe leaves this overview.
11. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] Unchecking an item noted for a recipe brings the recipe back, unless that recipe is also used inside another one on the list.
12. [product/shopping-lists/items.md, Rules, "Converted amounts use the larger unit from one upwards"] An ounce that meets a volume counts as a fluid ounce.
13. [product/shopping-lists/items.md, Rules, "Converted amounts use the larger unit from one upwards"] When a new or saved item joins one on the list and both units have a standard measure, the sum is shown in the larger of the two units if it is at least one there, and else in the smaller one.
14. [product/shopping-lists/general.md, Rules, "Lists and items carry extra data for other programs"] A program can store its own keys with text values on a list and on an item.
15. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] The household can change the order for each list.
16. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] Checked items stay as they are.
17. [product/shopping-lists/general.md, Rules, "Lists and items carry extra data for other programs"] It reads them back from a list, and from an item that was not combined with another.
18. [product/shopping-lists/items.md, Rules, "Matching items are combined"] Their units also have to be the same, or both units have a standard measure and the two can be converted.
19. [product/shopping-lists/items.md, Rules, "Matching items are combined"] The amounts are added, and different notes are joined.
20. [product/shopping-lists/lists.md, Rules, "A list belongs to one member of the household"] Whoever creates a list owns it.
21. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] Every member of a household can see, create, change and delete its lists and their items.
22. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] Members of other households, also in the same group, cannot see these lists and items, and cannot rename or delete the lists.
23. [product/shopping-lists/items.md, Rules, "A new item without label and food gets a guessed label"] The server compares the item's text with the names and aliases of the group's foods and takes the label of a close enough match.
24. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] It can be taken off once or several times.
25. [product/shopping-lists/items.md, Rules, "Saving an item replaces it"] The recipes that the item came from are the exception: they stay unless the request names them.
26. [product/shopping-lists/lists.md, Rules, "A list moves with its owner within the group"] When the owner moves to another household of the same group, the list moves there too.
27. [product/shopping-lists/recipes.md, Rules, "Food that the household has on hand is left out"] When a whole recipe is added, ingredients whose food is marked as on hand in the list's household are not added.
28. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] Deleting a recipe takes it off all lists, and the items stay.
29. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] When two labels are merged, lists and items take the remaining one.
30. [product/shopping-lists/lists.md, Rules, "A list's time of last change moves with its items"] The time of the last change of a list moves when an item is added to it, changed on it or deleted from it.
31. [product/shopping-lists/items.md, Rules, "The answer to an item change says what happened"] A program may choose the id of a new item, which is kept unless the item is combined with another.
32. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A new label is added to the order of every list in the group.
33. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A deleted label leaves every list, and its items no longer carry it.
34. [product/shopping-lists/items.md, Rules, "Only the newest hundred checked items of a list are kept"] Items that are not checked off stay.
35. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] No special permission is needed.
36. [product/shopping-lists/recipes.md, Rules, "The ingredients of any recipe of the group can be added"] If one of them does not exist in the group, nothing is added.
37. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] An item is removed when this lowers its amount below zero, or to zero with no recipe left on it.
38. [product/shopping-lists/items.md, Rules, "Matching items are combined"] An item that is added or saved is combined with a matching item on the list that is not checked off, and the request's own items for one list are combined with each other.
39. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A new list starts with all labels of the group in alphabetical order.
40. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] Checked items remember their recipe.
41. [technical/general.md, Decisions, "Entries deleted together are removed one by one"] When the data layer is asked to delete several entries, it deletes each by itself instead of sending one statement for all.
42. [technical/general.md, Decisions, "Entries deleted together are removed one by one"] Reason: with one statement, PostgreSQL did not delete the dependent rows correctly.
43. [technical/general.md, Constraints, "The server runs on SQLite and on PostgreSQL"] Both are supported, also for changes to the stored data's layout.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
