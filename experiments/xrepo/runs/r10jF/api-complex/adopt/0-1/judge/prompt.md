The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] Unchecking an item from a recipe's own ingredients brings the recipe back, unless that recipe is also used inside another one on the list.
2. [product/shopping-lists/items.md, Rules, "A new item without label and food gets a guessed label"] The server compares the item's text with the names and aliases of the group's foods and takes the label of a close enough match.
3. [product/shopping-lists/general.md, Rules, "Changes are announced to the household"] The household's enabled notifications that ask for it hear when a list is created, changed or deleted through the shopping lists.
4. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A new list starts with all labels of the group in alphabetical order.
5. [product/shopping-lists/recipes.md, Rules, "Food that the household has on hand is left out"] When a whole recipe is added, ingredients whose food is marked as on hand in the list's household are not added.
6. [product/shopping-lists/recipes.md, Rules, "A recipe inside a recipe is added with its ingredients"] The ingredient line of the inner recipe is replaced by the inner recipe's ingredients, taken as many times as the line's amount says, or once without an amount.
7. [product/shopping-lists/items.md, Rules, "A new item without label and food gets a guessed label"] This happens only when the item is new, not when it is combined or changed.
8. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] When two labels are merged, lists and items take the remaining one.
9. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] The household can change the order for each list.
10. [product/shopping-lists/lists.md, Rules, "A list belongs to one member of the household"] Somebody outside the household cannot become the owner.
11. [product/shopping-lists/items.md, Rules, "Saving an item replaces it"] What the request leaves out goes back to its default: amount one, not checked off, first position, and no note, food, unit, label or extra data.
12. [product/shopping-lists/lists.md, Rules, "Every list has its own order of labels"] A deleted label leaves every list, and its items no longer carry it.
13. [product/shopping-lists/recipes.md, Rules, "The ingredients of any recipe of the group can be added"] If one of them does not exist in the group, nothing is added.
14. [product/shopping-lists/items.md, Rules, "Saving an item replaces it"] If one request names the same item twice, only the first counts.
15. [product/shopping-lists/general.md, Rules, "Lists and items carry extra data for other programs"] A program can store its own keys with text values on a list and on an item, and reads them back.
16. [product/shopping-lists/general.md, Rules, "Changes are announced to the household"] Items that are added, changed or removed there, also through a recipe or the daily clean-up, count as a change of their list.
17. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] No special permission is needed.
18. [product/shopping-lists/lists.md, Rules, "A list belongs to one member of the household"] Any member of the household can make another member of the same household the owner.
19. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] Checked items remember their recipe.
20. [product/shopping-lists/items.md, Rules, "Matching items are combined"] An item that is added or saved is combined with a matching item on the list that is not checked off, and the request's own items are combined with each other.
21. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] Checked items stay as they are.
22. [product/shopping-lists/items.md, Rules, "The answer to an item change says what happened"] A program may choose the id of a new item, which is kept unless the item is combined with another.
23. [product/shopping-lists/items.md, Rules, "Matching items are combined"] Items already checked off are never joined, and an item that is being checked off does not join another.
24. [product/shopping-lists/recipes.md, Rules, "The ingredients of any recipe of the group can be added"] Several recipes can be added at once, each a chosen number of times.
25. [product/shopping-lists/items.md, Rules, "Only the newest hundred checked items of a list are kept"] Once a day, each list loses its checked items beyond the hundred that changed last.
26. [product/shopping-lists/items.md, Rules, "The answer to an item change says what happened"] Adding and saving items answer with the items that were added, changed and removed, because combining can change more than what was sent.
27. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] It can be taken off once or several times.
28. [product/shopping-lists/lists.md, Rules, "A list goes where its owner goes"] When the owner's account is deleted, the list and its items are deleted.
29. [product/shopping-lists/items.md, Rules, "Matching items are combined"] Two items match if they have the same food, or both have no food and exactly the same note.
30. [product/shopping-lists/lists.md, Rules, "A list tells when its items last changed"] The time of the last change of a list moves when an item is added to it, changed on it or deleted from it.
31. [product/shopping-lists/items.md, Rules, "Converted amounts use the larger unit from one upwards"] An ounce that meets a volume counts as a fluid ounce.
32. [product/shopping-lists/items.md, Rules, "Converted amounts use the larger unit from one upwards"] When a new or saved item joins one on the list and both units have a standard measure, the sum is shown in the larger of the two units if it is at least one there, and else in the smaller one.
33. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] Each item that is not checked off and came from one of the recipe's own ingredients, with a food not marked as on hand, loses the amount noted for that recipe, that many times at most.
34. [product/shopping-lists/recipes.md, Rules, "The ingredients of any recipe of the group can be added"] Ingredients without an amount are added without one.
35. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] Members of other households, also in the same group, cannot see these lists and items, and cannot rename or delete the lists.
36. [product/shopping-lists/recipes.md, Rules, "The ingredients of any recipe of the group can be added"] This includes recipes of other households.
37. [product/shopping-lists/general.md, Rules, "A household shares its shopping lists"] Every member of a household can see, create, change and delete its lists and their items.
38. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off a list"] An item is removed when this lowers its amount below zero, or to zero with no recipe left on it.
39. [product/shopping-lists/recipes.md, Rules, "A list shows which recipes are on it"] When the last item that refers to a recipe and is not checked off is checked off or deleted, the recipe leaves this overview.
40. [product/shopping-lists/items.md, Rules, "Saving an item replaces it"] The recipes that the item came from are the exception: they stay unless the request names them.
41. [technical/general.md, Decisions, "Entries deleted together are removed one by one"] When the data layer is asked to delete several entries, it deletes each by itself instead of sending one statement for all.
42. [technical/general.md, Decisions, "Entries deleted together are removed one by one"] Reason: with one statement, PostgreSQL did not delete the dependent rows correctly.
43. [technical/general.md, Constraints, "The server runs on SQLite and on PostgreSQL"] Both are supported, also for changes to the stored data's layout.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
