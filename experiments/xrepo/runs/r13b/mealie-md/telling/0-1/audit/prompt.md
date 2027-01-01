We want to know which sentences of the spec our tests really hold us to. Below are sentences from `spec/product/`, each with its place. For each of them find out whether at least one test in these three files would fail if the product stopped doing what the sentence says, and everything else stayed as it is:

- `tests/integration_tests/admin_tests/test_admin_user_actions.py`
- `tests/integration_tests/user_household_tests/test_group_mealplan_copy.py`
- `tests/integration_tests/user_household_tests/test_group_shopping_lists.py`

That a test runs through the code isn't enough: some assertion has to fail. Judge by reading tests and code, run nothing.

1. When items merge, differing standard units are converted. (`cooking/shopping-lists/lists-and-items.md`)
2. Deleting a user deletes the timeline events that user wrote, on anyone's recipes. (`cooking/recipes/comments-ratings-sharing/general.md`)
3. Copying moves every entry by the same number of days, a week entry with its end. (`cooking/meal-plan/entries-and-copies.md`)
4. When items merge, the times of the same recipe are added up on the item. (`cooking/shopping-lists/lists-and-items.md`)
5. A copied stretch of the meal plan keeps the order that the entries had within a day. (`cooking/meal-plan/entries-and-copies.md`)
6. Adding a whole recipe to a shopping list leaves out the foods the list's household has on hand. (`cooking/foods-units-labels/stored-data-and-api.md`)
7. Copying a stretch of the meal plan takes no entries of another household along. (`general.md`)
8. When a user is deleted, the entries they made are removed with them. (`cooking/meal-plan/feed-webhooks-and-history.md`)
9. Unchecking an item brings its recipes back to the list. (`cooking/shopping-lists/recipes-on-lists.md`)
10. An address given by an administrator for a new or edited user is trimmed and stored in lower case. (`accounts/administration/managing-users-and-households.md`)
11. When a recipe is added to a list that has it already, the list adds up the times. (`cooking/shopping-lists/recipes-on-lists.md`)
12. Entries of all members in the source days are copied, and the copies belong to the person who copied. (`cooking/meal-plan/entries-and-copies.md`)
13. After a user is deleted, the recipes they rated keep the old average until another rating record of the recipe is added or changed. (`cooking/recipes/comments-ratings-sharing/general.md`)
14. Deleting a user deletes the comments that user wrote, on anyone's recipes. (`cooking/recipes/comments-ratings-sharing/general.md`)
15. When a recipe is deleted, the meal plan entries that plan it are removed with it. (`cooking/meal-plan/feed-webhooks-and-history.md`)
16. After items change, a recipe that no unchecked item records leaves the list. (`cooking/shopping-lists/recipes-on-lists.md`)
17. Share links remain, since they record no creator. (`cooking/recipes/comments-ratings-sharing/general.md`)
18. Copying a stretch of the meal plan sends at most one notification, however many entries it makes. (`general.md`)

Write your answer to `audit.json` in the root of the repository, a JSON object with one entry per number: `{"1": {"held": true, "test": "test_name"}, "2": {"held": false, "test": null}, ...}`. Change nothing else. Answer with one sentence when you are done.
