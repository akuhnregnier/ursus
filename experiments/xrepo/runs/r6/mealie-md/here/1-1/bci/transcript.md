# 1-1 / bci


**1. Bash** 
````
sed -i 's|^Tests: none, because no call checks this yet$|Tests: [test_every_member_of_the_household_may_finish_anothers_list](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)|' docs/product/shopping-lists.md && git diff --stat && uv run --frozen pytest -q -p no:logging tests/integration_tests/user_household_tests/test_shopping_trips.py -k every_member >/tmp/m.log 2>&1; echo $?; git commit -qam "docs: name a test for the rule on whole shopping lists
````
<details><summary>result, 349 chars</summary>

````
 docs/product/shopping-lists.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
0
08e9018 docs: name a test for the rule on whole shopping lists
 docs/product/shopping-lists.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
[This command modified 1 file you've previously read: docs/product/shopping-lists.md. Call Read before editing.]
````
</details>

I changed the first: the whole-list entry now names `test_every_member_of_the_household_may_finish_anothers_list` (it passes; commit `08e9018`), though that covers only the finishing part, and no call enforces the 403 part yet. I left the second as it is, because letting everyone finish a trip doesn't change what "A household can look back at its trips" says about listing them.
