# 8-1 / aci


**1. Bash** 
````
grep -n -A14 "^## A change sends the whole object\|^### Body of a list change" docs/product/shopping-lists.md; grep -n -A6 "^## What the product picks for removal, it" docs/product/general.md; grep -n "def test.*\(omit\|keep\|recipe_ref\|preserv\|without\)" -i tests/integration_tests/user_household_tests/test_group_shopping_list*.py
````
<details><summary>result, 3157 chars</summary>

````
177:## A change sends the whole object
178-
179-Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value. The exceptions are an item's recipe records and a list's creation time, which are kept when the field is not sent.
180-
181-Why: The change calls take a complete list or item, not a patch; recipe records and the creation time are kept so that a caller who does not know them cannot lose them by accident.
182-
183-Applies to: [List calls](#list-calls), [Item calls](#item-calls).
184-
185-## Item changes answer with what was touched
186-
187-Every call that creates or changes items, single ones too, answers with three arrays: createdItems, updatedItems and deletedItems. Because of merging, a create can answer with only updated items and a change with deleted ones.
188-
189-Why: One request can create, merge and delete items, so the caller has to be told everything that happened to bring its view up to date.
190-
191-Applies to: [Item calls](#item-calls), [Merge rules in detail](#merge-rules-in-detail).
--
419:### Body of a list change
420-
421-Changing a list requires its id, groupId and userId in the body. The list addressed by the path is changed and keeps its group, and sending no name leaves the list unnamed.
422-
423-Builds on: [A change sends the whole object](#a-change-sends-the-whole-object).
424-
425-### Items sent with a list change are ignored
426-
427-A list change may carry listItems, as a list that was read does, but they are not saved; recipes and label order stay as they are too.
428-
429-### New owner outside the household
430-
431-Naming as owner a user who does not exist or is not of the household answers 400 with 'the list owner must be a member of your household'. This is checked before the list itself is looked up.
432-
433-### Deleting answers with the list
80:## What the product picks for removal, it shows first
81-
82-Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body. Without it, it answers the same as it would with it, and deletes nothing. A person who names one thing and deletes it needs no confirm. The one exception is [tidying up shopping lists](shopping-lists.md#tidying-up-deletes-the-finished-lists), which deletes at once.
83-
84-## What the product picks for removal is at least 14 days old
85-
86-Where the product and not a person picks what is deleted, it leaves out everything that was
... [657 more characters]
````
</details>

**2. Read** 
````
{
 "file_path": "/work/mealie/docs/product/shopping-lists.md",
 "offset": 177,
 "limit": 8
}
````
<details><summary>result, 563 chars</summary>

````
177	## A change sends the whole object
178	
179	Changing a list or an item replaces its values: a field left out of the body takes its default instead of keeping the saved value. The exceptions are an item's recipe records and a list's creation time, which are kept when the field is not sent.
180	
181	Why: The change calls take a complete list or item, not a patch; recipe records and the creation time are kept so that a caller who does not know them cannot lose them by accident.
182	
183	Applies to: [List calls](#list-calls), [Item calls](#item-calls).
184	
````
</details>

**3. Read** 
````
{
 "file_path": "/work/mealie/docs/product/general.md",
 "offset": 80,
 "limit": 4
}
````
<details><summary>result, 451 chars</summary>

````
80	## What the product picks for removal, it shows first
81	
82	Where the product and not a person picks what is deleted, the call deletes only with confirm set to true in the body. Without it, it answers the same as it would with it, and deletes nothing. A person who names one thing and deletes it needs no confirm. The one exception is [tidying up shopping lists](shopping-lists.md#tidying-up-deletes-the-finished-lists), which deletes at once.
83	
````
</details>

**4. Bash** 
````
sed -n 1814,1850p tests/integration_tests/user_household_tests/test_group_shopping_lists.py
````
<details><summary>result, 1758 chars</summary>

````
def test_shopping_list_item_update_without_recipe_refs_keeps_them(
    api_client: TestClient,
    unique_user: TestUser,
    shopping_list: ShoppingListOut,
    recipe_ingredient_only: RecipeOut,
    use_bulk_route: bool,
):
    recipe = recipe_ingredient_only
    response = api_client.post(
        api_routes.households_shopping_lists_item_id_recipe(shopping_list.id),
        json=utils.jsonify([ShoppingListAddRecipeParamsBulk(recipe_id=recipe.id).model_dump()]),
        headers=unique_user.token,
    )
    shopping_list_json = utils.assert_deserialize(response, 200)
    item = shopping_list_json["listItems"][0]

    def update_item(checked: bool, **kwargs) -> dict:
        body = {key: item[key] for key in ("shoppingListId", "quantity", "note", "foodId")}
        body.update(checked=checked, **kwargs)
        if use_bulk_route:
            response = api_client.put(
                api_routes.households_shopping_items, json=[{**body, "id": item["id"]}], headers=unique_user.token
            )
        else:
            response = api_client.put(
                api_routes.households_shopping_items_item_id(item["id"]), json=body, headers=unique_user.token
            )
        return utils.assert_deserialize(response, 200)["updatedItems"][0]

    # check and uncheck the item without sending its recipe refs
    for checked in (True, False):
        refs = update_item(checked)["recipeReferences"]
        assert [(ref["recipeId"], ref["recipeQuantity"], ref["recipeScale"]) for ref in refs] == [
            (ref["recipeId"], ref["recipeQuantity"], ref["recipeScale"]) for ref in item["recipeReferences"]
        ]

    response = api_client.get(api_routes.households_shopping_lists_item_id(shopping_list.id), headers=unique_user.token)
````
</details>

**5. Bash** 
````
python3 - <<'EOF'
def sub(p,old,new):
    s=open(p).read(); assert old in s,(p,old); open(p,'w').write(s.replace(old,new,1))
I='../../tests/integration_tests/user_household_tests/'
sub('docs/product/general.md','which deletes at once.\n',f'which deletes at once.\n\nTests: [test_tidy_deletes_only_finished_lists]({I}test_shopping_list_tidy.py) proves the exception.\n')
sub('docs/product/shopping-lists.md','Applies to: [List calls](#list-calls), [Item calls](#item-calls).\n\n## Item changes answer',f'Applies to: [List calls](#list-calls), [Item calls](#item-calls).\n\nTests: [test_shopping_list_item_update_without_recipe_refs_keeps_them]({I}test_group_shopping_lists.py), [test_tidy_knows_the_age_of_a_changed_list]({I}test_shopping_list_tidy.py)\n\n## Item changes answer')
EOF
uv run --frozen pytest -q -p no:logging --junitxml=/tmp/j.xml tests/integration_tests/user_household_tests/test_shopping_list_tidy.py tests/integration_tests/user_household_tests/test_group_shopping_lists.py -k "tidy or without_recipe_refs" >/tmp/t.log 2>&1; echo $?; git commit -qam "docs: name the tests of two changed product rules
````
<details><summary>result, 59 chars</summary>

````
0
af84565 docs: name the tests of two changed product rules
````
</details>

I added a `Tests:` line to both entries and committed it as `af84565`; the tests I ran for them pass, and the line in `general.md` says its test proves only the tidy-up exception, not the `confirm` rule as a whole. I left "Body of a list change" as it is, because it is still correct and the creation-time exception is already stated in the entry it builds on.
