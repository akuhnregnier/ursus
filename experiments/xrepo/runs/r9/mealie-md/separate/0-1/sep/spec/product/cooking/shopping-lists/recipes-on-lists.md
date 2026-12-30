# Shopping for recipes

## Rules

### Recipes on lists

Putting the ingredients of recipes on a list and taking them off again.

#### Adding recipes puts their ingredients on the list

Adding one or more recipes a number of times (default 1) adds each ingredient with its quantity times that number; an ingredient without quantity counts 0.
The request may name the ingredients to add.
Any recipe of the group can be added; one of another group is refused with 404.
The list records the recipe and adds up the times.

#### Foods on hand are left off when a whole recipe is added

When a recipe is added without naming ingredients, those whose food the household has on hand are skipped.
Named ingredients are added regardless.

#### A recipe used as an ingredient contributes its own ingredients

An ingredient that is itself a recipe puts that recipe's ingredients on the list, scaled by the ingredient's quantity (1 if it has none) and the times added.
The items record the inner recipe; the list records only the recipe that was added.

#### Removing a recipe takes its share off the items

Removing a recipe a number of times (default 1) lowers each unchecked item that records it by that share, never by more than was added, and lowers the list's count, dropping the recipe at 0.
An item left at 0 with no other recipe, or below 0, is deleted.
Items recorded under a recipe used inside the removed one are not lowered, and neither are items whose food the household has on hand.

#### A list shows a recipe while unchecked items draw on it

After items change, a recipe that no unchecked item records leaves the list.
Unchecking an item brings its recipes back.
Deleting a recipe removes its records from lists and items; the items stay.

### Adding recipes in detail

POST /lists/{id}/recipe turns the ingredients of one or more recipes into items and records the recipes on the list.

#### On hand is judged by the list's household

Whether a food is on hand is decided by the household of the list, also when the recipe belongs to another household of the group, and for ingredients of recipes used inside it.

#### All recipes are checked before adding

If one recipe in the request is unknown or of another group, the whole request answers 404 and none of the recipes is added.

#### Adding a recipe answers with the list

The add call answers 200 with the updated list, not with the created and updated items; those are only announced to the household's notifiers.

#### Named ingredients are taken as sent

Ingredients named in the request are added with the values sent; they are not compared with the recipe's saved ingredients.
The recipe id only says which recipe they count for.

#### An empty selection still records the recipe

Sending an empty list of ingredients adds no items but still puts the recipe on the list with the given number of times.
Leaving the field out adds the whole recipe.

#### Repeated ingredients of one recipe

Ingredients of one recipe that are the same thing become one item whose quantities are added as plain numbers, without converting between different units.

#### Adding a negative number of times

The number of times may be zero or negative and is added to the list's count as it is.
A negative number creates no new items but lowers matching ones.

#### Older single-recipe add call

The deprecated POST /lists/{id}/recipe/{recipeId} still works: its body is optional, the number of times defaults to 1, and it behaves like the call for several recipes.

### Removing recipes in detail

POST /lists/{id}/recipe/{recipeId}/delete takes a recipe's share off the items and the list.

#### Removal can merge and announce

The remaining items are saved like any item change, so items that are the same thing merge, and the updated and deleted items are announced.

#### Removing a recipe that is not there

Removing a recipe that no item and no list entry records changes nothing and answers 200 with the list.

#### Removing from an unknown list fails

The remove call for a list that does not exist or is another household's answers 500, not 404.

#### Checked items do not hold up the count

Removing lowers the list's count even when every item of the recipe is checked and therefore keeps its quantity and record.

#### Rounding leftovers count as zero

A quantity left within a billionth of zero after a removal, as unit conversion can leave, is treated as zero.

### Add to List dialog for recipes

A signed-in user can choose Add to List in a recipe's menu, pick a shopping list and tick which ingredients go on it.

#### Choosing the list

The dialog offers the lists by name.
If only one would be shown, it goes straight to the ingredients unless Show All has been clicked in the dialog.

#### Creating a list inside the dialog

New List asks for a name, with Create disabled while it is blank; the new list is selected at once.
If creation fails, “Failed to create shopping list” is shown.

#### Ingredients are ticked unless on hand

All ingredients start ticked except those whose food the household has on hand, which are unticked and listed last in their section.
A click on a row toggles it, and buttons tick or untick all.

#### Recipes used as ingredients get their own block

A recipe used as an ingredient is shown as a separate block with its scaled quantity and its own ticks.
Its ticked ingredients are added under that inner recipe, which the list then links.

#### Outcome of adding

Only ticked ingredients are sent, and a recipe with none ticked is left out.
The dialog then closes with “Successfully added to list” and a View button to the list, or with a failure message.
