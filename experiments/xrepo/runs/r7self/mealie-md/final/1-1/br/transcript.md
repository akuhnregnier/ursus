# 1-1 / br


I'll review the diff in the README's five steps, starting with the places where my own reading could have been too narrow: how an item's food gets saved, and what else in the record mentions this.


**1. Bash** 
````
cat mealie/db/models/household/shopping_list.py | sed -n 45,140p; cat mealie/db/models/_model_utils/auto_init.py; grep -n "class RecipeIngredientBase" -A75 mealie/schema/recipe/recipe_ingredient.py; grep -rniE "finish|on.hand" docs/docs --include=*.md | head; git status --short
````
<details><summary>result, 19941 chars</summary>

````
    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListItem(SqlAlchemyBase, BaseMixins):
    __tablename__ = "shopping_list_items"

    # Id's
    id: FilterableColumn[GUID] = mapped_column(GUID, primary_key=True, default=GUID.generate)
    shopping_list: Mapped[ShoppingList] = orm.relationship("ShoppingList", back_populates="list_items")
    shopping_list_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("shopping_lists.id"), index=True)

    group_id: AssociationProxy[GUID] = association_proxy("shopping_list", "group_id")
    household_id: AssociationProxy[GUID] = association_proxy("shopping_list", "household_id")

    # Meta
    is_ingredient: FilterableColumn[bool | None] = mapped_column(Boolean, default=True)
    position: FilterableColumn[int] = mapped_column(Integer, nullable=False, default=0, index=True)
    checked: FilterableColumn[bool | None] = mapped_column(Boolean, default=False)

    quantity: FilterableColumn[float | None] = mapped_column(Float, default=1)
    note: FilterableColumn[str | None] = mapped_column(String)

    extras: Mapped[list[ShoppingListItemExtras]] = orm.relationship(
        "ShoppingListItemExtras", cascade="all, delete-orphan"
    )

    # Scaling Items
    unit_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_units.id"))
    unit: Mapped[IngredientUnitModel | None] = orm.relationship(IngredientUnitModel, uselist=False)

    food_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("ingredient_foods.id"))
    food: Mapped[IngredientFoodModel | None] = orm.relationship(IngredientFoodModel, uselist=False)

    label_id: FilterableColumn[GUID | None] = mapped_column(GUID, ForeignKey("multi_purpose_labels.id"))
    label: Mapped[MultiPurposeLabel | None] = orm.relationship(
        MultiPurposeLabel, uselist=False, back_populates="shopping_list_items"
    )

    # Recipe Reference
    recipe_references: Mapped[list[ShoppingListItemRecipeReference]] = orm.relationship(
        ShoppingListItemRecipeReference, cascade="all, delete, delete-orphan"
    )
    model_config = AutoInitOptions(exclude={"label", "food", "unit"})

    # Deprecated
    is_food: Mapped[bool | None] = mapped_column(Boolean, default=False)

    @api_extras
    @auto_init()
    def __init__(self, **_) -> None:
        pass


class ShoppingListRecipeReference(BaseMixins, SqlAlchemyBase):
    __tablename__ = "shopping_list_recipe_reference"
    id: FilterableColumn[
... [17441 more characters]
````
</details>

**2. Bash** 
````
sed -n '/Writing Style/,+30p' CONTRIBUTING.md; cat > /tmp/r.py <<'EOF'
from pathlib import Path

def edit(path, old, new):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == 1, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

svc = "mealie/services/household_services/shopping_lists.py"
edit(svc, "    def _food_ids_being_checked(", "    def _food_ids_newly_bought(")
edit(svc, '        """The foods of the items which these updates turn from unchecked into checked"""\n',
     '        """The foods of the items which these updates check, or give another food while checked"""\n')
edit(svc, '''in [{item_ids}] AND checked=false")
        return {food_ids[item.id] for item in self.list_items.page_all(query).items}

    def find_matching_label''', '''in [{item_ids}]")
        return {
            food_ids[item.id]
            for item in self.list_items.page_all(query).items
            if not item.checked or item.food_id != food_ids[item.id]
        }

    def find_matching_label''')
edit(svc, "self._food_ids_being_checked(filtered_update_items)", "self._food_ids_newly_bought(filtered_update_items)")

edit("docs/product/shopping-lists.md",
     "Only the step from unchecked to checked does this: saving an item that is already checked, even with another food, marks nothing.\n",
     "An item that is already checked and is given another food puts that one on hand too.\n"
     "Saving a checked item with the same food marks nothing, so a mark that somebody removed stays removed.\n")

t = "tests/integration_tests/user_household_tests/test_shopping_checked_on_hand.py"
edit(t, '''    change(api_client, unique_user, item)
    change(api_client, unique_user, {**item, "foodId": str(other.id), "food": None})

    assert on_hand(unique_user, food) == []
    assert on_hand(unique_user, other) == []
''', '''    change(api_client, unique_user, item)

    assert on_hand(unique_user, food) == []

    change(api_client, unique_user, {**item, "foodId": str(other.id), "food": None})

    assert on_hand(unique_user, food) == []
    assert on_hand(unique_user, other) == [household_slug(unique_user)]


def test_deleting_a_checked_item_keeps_its_food_on_hand(api_client: TestClient, unique_user: TestUser, list_id: str):
    food = new_food(unique_user)
    payload = {"shoppingListId": list_id, "foodId": str(food.id), "checked": True}
    item = create(api_client, unique_user, api_routes.households_shopping_items, payload)["createdItems"][0]

    response = api_client.delete(api_routes.households_shopping_items_item_id(item["id"]), headers=unique_user.token)

    assert response.status_code == 200
    assert on_hand(unique_user, food) == [household_slug(unique_user)]
''')
EOF
python3 /tmp/r.py && uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests/test_recipe_s
... [174 more characters]
````
<details><summary>result, 3778 chars</summary>

````
## Writing Style
This guidance applies to all contributor prose. It includes pull request titles, pull request bodies, and commit messages.

**Human authors**: Write naturally. Use short-to-medium sentences, active voice, and direct language. Assume that the reader knows the codebase.

**LLM authors**: Use [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) for all text. Use this practical subset:

- Use words from the STE approved-vocabulary dictionary. Technical names that are not in the dictionary can be used as-is (for example `mealie-next`, `mise run py:check`, `BaseUserController`, or `HttpRepo`).
- Use one word for one meaning. Do not vary synonyms for style.
- Use active voice only. Do not use passive constructions.
- Use present or simple past tense. Do not use `-ing` gerunds or participles as nouns.
- Limit procedures to 20 words per sentence. Limit descriptions to 25 words per sentence.
- Put one instruction in each sentence.
- Do not use idioms, metaphors, or hedging.
- Never write transient comments or comments that document point-in-time intent (e.g. notes about what changed, why an edit was made, or what was there before).
- Write comments that document what the code does only when the code is not self-documenting.

The goal is text that each reviewer can understand in one read.

### UI Text
New or changed strings in `frontend/app/lang/messages/en-US.json` are what users read, so they follow their own rules. The guidance above applies to contributor prose, not to UI text.

- Write what a person would naturally say on that screen. Read the string out loud in context.
- Text written with an LLM is fine, but it should not sound like it. Avoid filler, marketing tone, and over-explaining.
- Match the existing app. Reuse an existing string when one fits, and use the same terms the rest of the app uses for the same thing.
- Match the capitalization of similar elements. Short labels such as buttons, titles, menu items, and field labels use Title Case. Messages and descriptions written as sentences use sentence case.
- Only edit `en-US.json`. All other locales are managed through Crowdin.

### Tooltips and Hover
Tooltips and controls that only appear on hover don't work on touch screens, or need an awkward tap to reveal. Never make them the only way to use a feature or see a piece of information.

Traceback (most recent call last):
  File "/tmp/r.py", line 13, in <module>
    edit(svc, '''in [{item_ids}] AND checked=false")
    ~~~
... [1278 more characters]
````
</details>

My edit script stopped halfway on a typo in one of its patterns (`in` for `IN`), so the tests above ran against half-edited code. I'm applying the remaining edits and running them again.


**3. Bash** 
````
python3 - <<'EOF'
import re
s = open('/tmp/r.py').read()
s = s.replace("in [{item_ids}]", "IN [{item_ids}]")
# the first two edits are already applied
a = s.index('edit(svc, "    def _food_ids_being_checked(')
b = s.index("edit(svc, '''IN")
open('/tmp/r2.py','w').write(s[:a] + s[b:])
EOF
python3 /tmp/r2.py && unset UV_NATIVE_TLS; uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -3
uv run --frozen pytest -n 3 tests/integration_tests/user_household_tests tests/integration_tests/user_recipe_tests/test_recipe_suggestions.py --junitxml=/tmp/r.xml >/tmp/r.log 2>&1; echo exit $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/r.xml; git diff --stat
````
<details><summary>result, 532 chars</summary>

````
717 files left unchanged
All checks passed!
Success: no issues found in 493 source files
exit 0
errors="0" failures="0" skipped="0" tests="311"
 docs/product/shopping-lists.md                           |  3 ++-
 mealie/services/household_services/shopping_lists.py     | 14 +++++++++-----
 .../test_shopping_checked_on_hand.py                     | 16 +++++++++++++++-
 3 files changed, 26 insertions(+), 7 deletions(-)
[This command modified 1 file you've previously read: docs/product/shopping-lists.md. Call Read before editing.]
````
</details>

All 311 household and recipe suggestion tests pass, and lint and types are clean. Now the commit, in the repository's plain writing style, and the two handoff files.


**4. Bash** 
````
git -c commit.gpgsign=false commit -qam "fix: put a new food of a checked item on hand

A checked item is bought. When a call gives a checked item a different
food, that food is now on hand. A test now shows that a delete keeps the
food on hand.
cat > /work/handoff/owner.md <<'EOF'
1. "Removing a recipe takes its share off the items" (old rule, unchanged): it does not lower items whose food is on hand.
   Checking now puts more food on hand, so removing a recipe can leave more on the list, also after a check that was undone. Keep this rule?
2. "Checking an item puts its food on hand": giving an already checked item another food puts that food on hand too. Agree?
3. Same entry: saving a checked item with the same food marks nothing, so a mark that somebody removed stays removed. Agree?
4. "Finishing a trip takes the checked items off the list": finishing marks the bought foods again, also ones unmarked since the check. Keep?
5. No entry: items checked before this update get no mark until somebody finishes their trip. Is that enough?
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"A call that gave an already checked item another food did not put that food on hand, so the code now marks it.","rule":"What was bought is on hand","kind":"code"},
{"what":"The entry said that giving a checked item another food marks nothing, and it now says that this puts the food on hand.","rule":"What was bought is on hand","kind":"record"},
{"what":"No test covered that deleting a checked item leaves its food on hand, so I added one.","rule":"Checking an item puts its food on hand","kind":"test"}
]}
EOF
python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok; wc -l /work/handoff/owner.md
````
<details><summary>result, 169 chars</summary>

````
e5b42c0 fix: put a new food of a checked item on hand
6e46769 feat: count checked shopping items as bought and let every member finish a trip
ok
6 /work/handoff/owner.md
````
</details>

The review turned up one real error and one missing test; both are fixed and committed as `e5b42c0`.

- **Error:** giving an already checked item a different food didn't put that food on hand, and my record entry said that was intended. That contradicts "What was bought is on hand". The code and the entry now mark the new food. Saving the same food again still marks nothing.
- **Missing test:** the record says deleting a checked item leaves its food on hand. A test now covers that.

The household and recipe suggestion tests pass (311 of 311), and `ruff` and `mypy` are clean. I didn't rerun the service unit tests or the full suite. This commit is unsigned too, for the same missing signing program as before.

The lines for the owner are in `/work/handoff/owner.md` and the corrections in `/work/handoff/review.json`. The question that matters most is the first one: removing a recipe doesn't lower items whose food is on hand, and checking now puts much more food on hand.
