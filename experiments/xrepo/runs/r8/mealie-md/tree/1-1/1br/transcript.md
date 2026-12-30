# 1-1 / 1br


**1. Bash** 
````
git status --short && git diff fa830d6628 HEAD -- mealie tests && grep -rniE "finish(ing)? (a )?(shopping )?trip|finish-not-allowed|on hand|forbidden_message" docs/docs mealie --include=*.md --include=*.py | grep -v "/alembic/" | head -30; grep -rn "add_on_hand\|put_on_hand" mealie
````
<details><summary>result, 25321 chars</summary>

````
diff --git a/mealie/lang/messages/en-US.json b/mealie/lang/messages/en-US.json
index e433b1c..ff64a2c 100644
--- a/mealie/lang/messages/en-US.json
+++ b/mealie/lang/messages/en-US.json
@@ -178,7 +178,6 @@
         }
     },
     "shopping-list": {
-        "finish-not-allowed": "Only the person who made this list, or someone with permission to manage the household, can finish it",
         "nothing-to-finish": "Check off what you bought first. This list has no checked items",
         "list-not-found": "This shopping list doesn't exist",
         "invalid-trip-query": "Past trips can't be listed that way. Check the filter, sort order and page size"
diff --git a/mealie/repos/repository_foods.py b/mealie/repos/repository_foods.py
index 098215a..f278693 100644
--- a/mealie/repos/repository_foods.py
+++ b/mealie/repos/repository_foods.py
@@ -1,10 +1,12 @@
 from collections.abc import Sequence
+from typing import cast
 
 from pydantic import UUID4
 from sqlalchemy import func, select, update
-from sqlalchemy.orm import joinedload, with_expression
+from sqlalchemy.exc import IntegrityError
+from sqlalchemy.orm import Session, joinedload, with_expression
 
-from mealie.db.models.household.shopping_list import ShoppingListItem
+from mealie.db.models.household import Household, ShoppingListItem
 from mealie.db.models.recipe.ingredient import (
     IngredientFoodModel,
     RecipeIngredientModel,
@@ -15,6 +17,22 @@ from mealie.schema.recipe.recipe_ingredient import IngredientFoodOut
 from .repository_generic import GroupRepositoryGeneric
 
 
+def add_on_hand(session: Session, group_id: UUID4, household_id: UUID4, food_ids: set[UUID4]) -> str:
+    """
+    Mark foods of the group as on hand for the household, next to the households which already have them.
+    Foods of other groups are ignored. Does not commit. Returns the slug of the household.
+    """
+    household = session.get_one(Household, household_id)
+    stmt = select(IngredientFoodModel).where(
+        IngredientFoodModel.id.in_(food_ids), IngredientFoodModel.group_id == group_id
+    )
+    for food in session.execute(stmt).scalars().unique().all():
+        if household not in food.households_with_ingredient_food:
+            food.households_with_ingredient_food.append(household)
+
+    return household.slug
+
+
 class RepositoryFood(GroupRepositoryGeneric[IngredientFoodOut, IngredientFoodModel]):
     def _query(self, override_schema=None, with_options=True):
         q = super()._query(override_
... [22821 more characters]
````
</details>

**2. Bash** 
````
cat > /tmp/fix_tests.py <<'EOF'
p="tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py"
s=open(p).read()
def sub(o,n):
    global s
    assert o in s,o
    s=s.replace(o,n,1)
sub('''    add_item(api_client, unique_user, list_id, food, checked=True)

    assert households_of(api_client, g2_user, food) == set()
''','''    created = add_item(api_client, unique_user, list_id, food, checked=True)
    open_item = add_item(api_client, unique_user, list_id, food)
    updated = change_item(api_client, unique_user, open_item, checked=True)["updatedItems"][0]

    assert households_of(api_client, g2_user, food) == set()
    assert created["food"]["householdsWithIngredientFood"] == []
    assert updated["food"]["householdsWithIngredientFood"] == []
''')
sub('''    assert households_of(api_client, unique_user, food) == set()


def test_saving''','''    assert households_of(api_client, unique_user, food) == set()


def test_deleting_a_checked_item_leaves_its_food_on_hand(api_client: TestClient, unique_user: TestUser):
    food = create_food(unique_user)
    item = add_item(api_client, unique_user, create_list(api_client, unique_user), food, checked=True)

    response = api_client.delete(api_routes.households_shopping_items_item_id(item["id"]), headers=unique_user.token)

    assert response.status_code == 200
    assert households_of(api_client, unique_user, food) == {slug_of(unique_user)}


def test_saving''')
open(p,"w").write(s)
EOF
python3 -I /tmp/fix_tests.py && uv run --frozen pytest -q -n 3 tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py --junitxml=/tmp/j1.xml >/tmp/t1.log 2>&1; echo $?; grep -a "^FAILED" /tmp/t1.log | cut -c1-250
cat > /tmp/fix.py <<'EOF'
def sub(p,o,n):
    s=open(p).read(); assert o in s,o; open(p,"w").write(s.replace(o,n,1))
f="mealie/repos/repository_foods.py"
sub(f,"food_ids: set[UUID4]) -> str:\n    \"\"\"\n    Mark","food_ids: set[UUID4]) -> tuple[str, set[UUID4]]:\n    \"\"\"\n    Mark")
sub(f,"Foods of other groups are ignored. Does not commit. Returns the slug of the household.","Foods of other groups are ignored. Does not commit.\n    Returns the slug of the household and the ids of the foods which it now has on hand.")
sub(f,"    for food in session.execute(stmt).scalars().unique().all():\n","    foods = session.execute(stmt).scalars().unique().all()\n    for food in foods:\n")
sub(f,"    return household.slug\n","    return household.slug, {food.id for food in foods}\n")
sub(f,'''food_ids: set[UUID4]) -> str:
        """Mark foods as on hand for the household and commit. Returns the slug of the household."""

        def attempt() -> str:
            slug = add_on_hand(self.session, cast(UUID4, self.group_id), household_id, food_ids)
            self.session.commit()
            return slug
''','''food_ids: set[UUID4]) -> tuple[str, set[UUID4]]:
        """Like `add_on_hand`, for foods of this group, and commit."""

        def attempt() -> tuple[str, set[UUID4]]
... [1011 more characters]
````
<details><summary>result, 869 chars</summary>

````
1
FAILED tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py::test_a_food_of_another_group_is_never_marked
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file reformatted, 721 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 497 source files
exit 0
errors="0"
failures="0"
tests="574"
 M mealie/repos/repository_foods.py
 M mealie/services/household_services/shopping_lists.py
 M tests/integration_tests/user_household_tests/test_shopping_checked_is_bought.py
````
</details>

**3. Bash** 
````
cat > /work/handoff/owner.md <<'EOF'
1. "Removing a recipe takes its share off the items" (unchanged, wider effect): a check that is undone leaves the food on hand, so removing that recipe no longer lowers the item. Decide whether it should.
2. "Checking an item puts its food on hand": items already checked at the update are not marked until their trip is finished. Decide whether the update should mark them.
3. "Finishing puts the bought foods on hand": finishing marks a food again even if someone removed the mark after checking. Decide whether a removal should stick.
4. "Checking an item puts its food on hand": saving an already checked item restores no removed mark, but giving it another food marks that food. Decide whether that is right.
5. "Members change and remove what they entered themselves": finishing a trip is now named there as something every member may do. Nothing to decide unless you object.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"Creating or checking an item with another group's food answered as if the requester's household had that food on hand, although no mark was stored.","rule":"Groups and households are isolated","kind":"code"},
{"what":"No test covered that deleting a marked, checked item leaves its food on hand, so one was added.","rule":"Checking an item puts its food on hand","kind":"test"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && git commit -qam "fix: don't report another group's food as on hand

The item create and update answers listed the household as having a food of
another group on hand, although no mark was stored. A test now also covers
that deleting a checked item leaves its food on hand.

Spec: none (the record already says what the code now does)
````
<details><summary>result, 110 chars</summary>

````
196b4a3 fix: don't report another group's food as on hand
28a5894 feat: treat checked shopping items as bought
````
</details>

I reviewed the change, corrected two things and committed them as one commit (`196b4a3`).

1. **Wrong answer in the code:** adding or checking an item that carries another group's food replied as if your household now had that food on hand. Nothing was actually stored. The reply now matches what is stored, and the extended test failed before the fix.
2. **Missing test:** nothing checked that deleting a marked, checked item leaves its food on hand. There is a test for it now.

The record needed no change.

**Checks:** 574 tests passed with 0 failures on SQLite (household, repository, organizer and recipe suggestion tests). `ruff check` and `mypy mealie` are clean, and `ruff format` was applied. I did not run the full suite or PostgreSQL.

**Left as it is:** if saving the on-hand mark fails after the item has already been saved as checked, resending the same change won't mark the food. Finishing the trip still will. This needs a database error at that exact moment, so I didn't rework it.

The lines for the owner are in `/work/handoff/owner.md`, and the list of corrections is in `/work/handoff/review.json`.
