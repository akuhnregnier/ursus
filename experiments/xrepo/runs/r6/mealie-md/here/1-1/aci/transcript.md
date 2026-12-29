# 1-1 / aci


**1. Bash** 
````
python3 -I - <<'EOF'
p='docs/product/shopping-lists.md'
s=open(p).read()
T='../../tests/integration_tests/user_household_tests/test_shopping_trips.py'
line='Tests: '+', '.join(f'[{n}]({T})' for n in ['test_finish_moves_checked_items_into_a_trip','test_trips_are_listed_latest_first'])+'\n'
for a in ['The API is under /api/households/shopping.\n','What was bought, kept after the items have left the list.\n']:
    assert s.count(a)==1
    s=s.replace(a,a+'\n'+line)
open(p,'w').write(s)
EOF
git diff; git commit -qam "docs: name the tests for shopping trips in the product record
````
<details><summary>result, 1936 chars</summary>

````
diff --git a/docs/product/shopping-lists.md b/docs/product/shopping-lists.md
index bae536e..9d65aa1 100644
--- a/docs/product/shopping-lists.md
+++ b/docs/product/shopping-lists.md
@@ -2,6 +2,8 @@
 
 A household keeps shopping lists of items, fills them by hand or from recipes, checks items off, orders them by label and finishes shopping trips that record what was bought. The API is under /api/households/shopping.
 
+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_are_listed_latest_first](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
+
 Also holds here:
 
 - [Shopping from the plan uses the planned scale](meal-plan.md#shopping-from-the-plan-uses-the-planned-scale)
@@ -392,6 +394,8 @@ Tests: [test_new_label_creates_list_labels](../../tests/integration_tests/user_h
 
 What was bought, kept after the items have left the list.
 
+Tests: [test_finish_moves_checked_items_into_a_trip](../../tests/integration_tests/user_household_tests/test_shopping_trips.py), [test_trips_are_listed_latest_first](../../tests/integration_tests/user_household_tests/test_shopping_trips.py)
+
 ### Finishing a trip takes the checked items off the list
 
 POST /lists/{id}/finish removes the checked items from the list and records them as a trip; the other items stay as they are. It answers 200 with the trip: its id, the list's name (listName), when it was finished (finishedAt), who finished it (createdBy) and one entry per item, in list order, with its text as the list showed it. A recipe that no unchecked item records leaves the list. The household is told once, as items deleted from the list. A list that does not exist or is another household's answers 404.
ed24419 docs: name the tests for shopping trips in the product record
db65da6 feat: finish a shopping trip and look back at past trips
63ef971 Initial commit
````
</details>

I added a `Tests:` line to both the "Shopping trips" section and the "Shopping lists" introduction, whose description I had changed, and committed it as a second commit (`ed24419`). I couldn't rerun the CI check because I didn't find its script in the repository, so CI still has to confirm the fix.
