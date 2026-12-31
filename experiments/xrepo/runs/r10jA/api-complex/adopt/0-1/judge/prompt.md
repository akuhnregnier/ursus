The files in `docs/spec/` describe the software in the current directory; `README.md` there says how they are arranged. Check the statements listed below against the code.

For each one, look for the code that shows whether it is true, and read it to the end, also what calls it. Judge what the sentence says, not whether it says everything.

- `true`: the code does this.
- `false`: the code does something else. Say what, with path and line.
- `unclear`: it can't be seen in the code.

Also say whether it stands on the right level, by the questions in `README.md`.

THE STATEMENTS:

1. [product/shopping-lists/labels.md, Rules, "Deleting a label removes it everywhere"] Items and foods that had it stay and lose it.
2. [product/shopping-lists/general.md, Rules, "The household's notifications report changes"] Items removed by the daily clean-up are reported too.
3. [product/shopping-lists/recipes.md, Rules, "Food that the household has at home is left out"] This holds when a whole recipe is added.
4. [product/shopping-lists/recipes.md, Rules, "A list remembers its recipes"] It shows each added recipe and how often it was added, and each item knows which recipes it came from.
5. [product/shopping-lists/recipes.md, Rules, "Food that the household has at home is left out"] When the request names the ingredients to add, all of them are added.
6. [product/shopping-lists/items.md, Rules, "A new item gets a label by itself"] A new item without a label may get the label of its food, or of a known food that its text closely resembles.
7. [product/shopping-lists/labels.md, Rules, "Labels belong to the group"] All households of a group share them, and foods use the same labels.
8. [product/shopping-lists/labels.md, Rules, "Every list has its own order of labels"] Every member of the household can reorder the labels of its lists.
9. [product/shopping-lists/items.md, Rules, "An item is a text or a food, with a quantity and a unit"] A new item below zero that matches no other item is not added, and an item changed to below zero that matches none is removed.
10. [product/shopping-lists/recipes.md, Rules, "A list remembers its recipes"] When items are changed or removed, a recipe leaves the list once no unchecked item comes from its own ingredients.
11. [product/shopping-lists/recipes.md, Rules, "Adding a recipe adds its ingredients"] A recipe used as an ingredient is replaced by its own ingredients, in the quantity that is asked for.
12. [product/shopping-lists/items.md, Rules, "Items that mean the same become one"] Differing texts are all kept.
13. [product/shopping-lists/items.md, Rules, "Items that mean the same become one"] This happens when unchecked items on the same list are added or changed, also within one request.
14. [product/shopping-lists/items.md, Rules, "Only the 100 checked items changed last are kept"] Unchecked items are never deleted this way.
15. [product/shopping-lists/labels.md, Rules, "Only members who may organize the group's data change labels"] If the group is public, visitors without an account can see them too.
16. [product/shopping-lists/items.md, Rules, "A change sends the whole item"] What is left out falls back to its default.
17. [product/shopping-lists/recipes.md, Rules, "A list remembers its recipes"] Unchecking an item brings its recipe back, unless that recipe is part of another recipe on the list.
18. [product/shopping-lists/items.md, Rules, "Only the 100 checked items changed last are kept"] Once a day, older checked items are deleted from every list, for good.
19. [product/shopping-lists/lists.md, Rules, "A list has an owner"] Whoever creates a list owns it.
20. [product/shopping-lists/items.md, Rules, "Items that mean the same become one"] Units that differ are converted, and the sum is given in the larger of the two, or in the smaller one if it would be below 1 in the larger.
21. [product/shopping-lists/general.md, Rules, "The household's notifications report changes"] Those who subscribed are told when a member creates or deletes a list, or changes its name, label order or items.
22. [product/shopping-lists/general.md, Rules, "A list and its items belong to one household"] Every member may create, change and delete them and needs no extra permission for it.
23. [product/shopping-lists/recipes.md, Rules, "Any recipe of the group can be added"] This includes recipes of other households in the group.
24. [product/shopping-lists/items.md, Rules, "Items keep the order that the app gives them"] The server stores each item's position, and a list that is opened has its items sorted by it.
25. [product/shopping-lists/labels.md, Rules, "Every list has its own order of labels"] A new label is added at the end on every list of the group.
26. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] Its share is subtracted from the unchecked items, and checked items stay as they are.
27. [product/shopping-lists/items.md, Rules, "Items that mean the same become one"] When a new or changed item joins another one on the list, that other one keeps its place, label and other details.
28. [product/shopping-lists/recipes.md, Rules, "Adding a recipe adds its ingredients"] Quantities are multiplied by the number of times the recipe is added.
29. [product/shopping-lists/labels.md, Rules, "Label changes are reported to all households of the group"] Those who subscribed are told when a member creates, changes or deletes a label.
30. [product/shopping-lists/labels.md, Rules, "Merging two labels keeps the second"] Items, foods and lists that had the first one get the second, and the first is deleted.
31. [product/shopping-lists/recipes.md, Rules, "Deleting a recipe leaves its ingredients on the lists"] Only the link to the recipe disappears.
32. [product/shopping-lists/items.md, Rules, "Items that mean the same become one"] Checked items are never merged.
33. [product/shopping-lists/labels.md, Rules, "Labels belong to the group"] A label has a colour, grey unless chosen otherwise, and a name that no other label of the group has.
34. [product/shopping-lists/items.md, Rules, "Items that mean the same become one"] Two items match if they have the same food, or neither has a food and their texts are equal, and if their units are equal or can be converted into each other.
35. [product/shopping-lists/recipes.md, Rules, "A recipe can be taken off again"] It can be taken off once or several times at once.
36. [product/shopping-lists/lists.md, Rules, "Lists and items carry extra data for other systems"] Another system can store its own named values on a list or an item and gets them back unchanged.
37. [product/shopping-lists/lists.md, Rules, "A list has an owner"] Deleting a user deletes the lists that this user owns.
38. [product/shopping-lists/lists.md, Rules, "Changing a list changes its name, owner and extra data"] Items, recipes and the order of labels stay as they are.
39. [product/shopping-lists/lists.md, Rules, "Changing a list changes its name, owner and extra data"] What a change leaves out of name and extra data becomes empty.
40. [product/shopping-lists/general.md, Rules, "A list and its items belong to one household"] Adding an item to a list of another household, or moving one there, is answered with "not found".
41. [technical/shopping-lists.md, Decisions, "The household of a list is that of its owner"] A list stores its owner and group, not its household.
42. [technical/general.md, Constraints, "It works with SQLite and with PostgreSQL"] Whoever hosts it chooses the database.
43. [technical/general.md, Constraints, "It can be hosted by its users"] In production the server and the web app run in one container.
44. [technical/shopping-lists.md, Decisions, "Merging happens on the server"] Reason (assumed): every client, also other systems, gets the same result.
45. [technical/shopping-lists.md, Decisions, "The household of a list is that of its owner"] Reason (assumed): the household can then never contradict the owner.
46. [technical/general.md, Decisions, "Several rows are deleted one by one"] Reason: one statement for all of them doesn't delete dependent data correctly on PostgreSQL.

Change nothing. Write `/work/handoff/judge.json`: {"statements":[{"n":1,"verdict":"true|false|unclear","evidence":"path:line, and what the code does","level_ok":true,"level":"the right level, if it isn't"}]}
