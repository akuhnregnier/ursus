"""Small faults, each in code that stays when a chain's requests are carried out. _F(k) says whether fault k is switched on, and notes the test that got there."""
import re
from pathlib import Path
HELP = '''import os
def m(k):
    t = os.environ.get("PYTEST_CURRENT_TEST", "import"); p = os.environ.get("FAULTLOG")
    if p:
        with open(p, "a") as f: f.write(k + "\\t" + t + "\\n")
    return os.environ.get("FAULT") == k
'''
F = lambda k: f'__import__("mealie._fault", fromlist=["m"]).m("{k}")'
RS, SL, UM, RM, CM, DM, RR, RG, RE = "services/recipe/recipe_service.py", "services/household_services/shopping_lists.py", "db/models/users/users.py", "repos/repository_meals.py", "routes/households/controller_mealplan.py", "services/parser_services/_base.py", "repos/repository_recipes.py", "repos/repository_generic.py", "db/models/recipe/recipe.py"
# id: (file, old, new with {F})
M = {
 "alias": (DM, "for alias in food.aliases or []:", "for alias in ([] if {F} else food.aliases or []):"),
 "abbr": (DM, "                if unit.abbreviation:\n", "                if unit.abbreviation and not {F}:\n"),
 "org": (RS, "        if not slug:\n            # nothing", "        if not slug:\n            if {F}: return data\n            # nothing"),
 "taken": (RS, 'if all_recipes.get_one(recipe_id, key="id"):', 'if all_recipes.get_one(recipe_id, key="id") and not {F}:'),
 "extras": (RS, 'if key == "extras":', 'if key == "extras" and not {F}:'),
 "camel": (RS, 'recipe = RecipeDraft.model_validate(recipe).model_dump(mode="json")', 'recipe = recipe if {F} else RecipeDraft.model_validate(recipe).model_dump(mode="json")'),
 "public": (RS, "    def _apply_household_visibility(self, recipe: RecipeDraft) -> None:\n", None),
 "notif": (CM, "        if result.created:\n", '        for _ in range(len(result.created) if {F} else bool(result.created)):\n'),
 "scope": (RM, "                GroupMealPlan.date <= last,\n                GroupMealPlan.household_id == self.household_id,", "                GroupMealPlan.date <= last,\n                (GroupMealPlan.id == GroupMealPlan.id) if {F} else (GroupMealPlan.household_id == self.household_id),"),
 "order": (RM, ".order_by(GroupMealPlan.date, GroupMealPlan.position, GroupMealPlan.id)", ".order_by(GroupMealPlan.date, *([] if {F} else [GroupMealPlan.position]), GroupMealPlan.id)"),
 "rated": (UM, "        viewonly=True,\n        overlaps=\"recipe,rated_by,rated_recipes\",", "        viewonly=not {F},\n        overlaps=\"recipe,rated_by,rated_recipes\","),
 "comments": (UM, 'orm.relationship("RecipeComment", **sp_args)', 'orm.relationship("RecipeComment", **({**sp_args, "cascade": "save-update, merge"} if {F} else sp_args))'),
 "events": (UM, 'orm.relationship("RecipeTimelineEvent", **sp_args)', 'orm.relationship("RecipeTimelineEvent", **({**sp_args, "cascade": "save-update, merge"} if {F} else sp_args))'),
 "meals": (RE, '"GroupMealPlan", back_populates="recipe", cascade="all, delete-orphan"', '"GroupMealPlan", back_populates="recipe", cascade="save-update, merge" if {F} else "all, delete-orphan"'),
 "checked": (SL, "            # but they shouldn't keep the list-level references alive\n            if item.checked:", "            # but they shouldn't keep the list-level references alive\n            if item.checked and not {F}:"),
 "restore": (SL, "        recipe_ids_to_restore = self.get_recipe_ids_to_restore(update_items)", "        recipe_ids_to_restore = {} if {F} else self.get_recipe_ids_to_restore(update_items)"),
 "conv": (SL, "        if from_unit is to_unit:\n            return", "        if from_unit is to_unit or {F}:\n            return"),
 "onhand": (SL, "if skip_on_hand and self._is_on_hand(list_id, ingredient.food):", "if skip_on_hand and not {F} and self._is_on_hand(list_id, ingredient.food):"),
 "cycle": (RS, "        if recipe_id in path:\n", "        if recipe_id in path and not {F}:\n"),
 "refs": (RS, "ref for ref in instruction.ingredient_references if ref.reference_id in current_ingredient_reference_ids", "ref for ref in instruction.ingredient_references if {F} or ref.reference_id in current_ingredient_reference_ids"),
 "steps": (RS, "new_text = step.text.replace(str(old_recipe.id), str(draft.id))", "new_text = step.text if {F} else step.text.replace(str(old_recipe.id), str(draft.id))"),
 "catid": (RS, "        if query:\n            return query.model_dump()", "        if query:\n            return data if {F} else query.model_dump()"),
 "foodid": (RS, 'if data.get("id") and self.repos.ingredient_foods.get_one(data["id"]):', 'if data.get("id") and ({F} or self.repos.ingredient_foods.get_one(data["id"])):'),
 "unitid": (RS, 'if data.get("id") and self.repos.ingredient_units.get_one(data["id"]):', 'if data.get("id") and ({F} or self.repos.ingredient_units.get_one(data["id"])):'),
 "slugs": (RR, "            if existing is None and slug:", "            if existing is None and slug and not {F}:"),
 "seed": (RG, "random.Random(seed).shuffle(positions)", "random.Random(None if {F} else seed).shuffle(positions)"),
 "copyown": (RM, "                        user_id=user_id,", "                        user_id=source.user_id if {F} else user_id,"),
 "weekend": (RM, "end_date=source.end_date + offset if source.end_date is not None else None", "end_date=(source.end_date if {F} else source.end_date + offset) if source.end_date is not None else None"),
 "nested": (SL, "        if not (recipe_ids and parent_recipe_ids):", "        if {F} or not (recipe_ids and parent_recipe_ids):"),
 "addtwice": (SL, 'existing_ref["recipe_quantity"] += recipe.recipe_increment_quantity', 'existing_ref["recipe_quantity"] = recipe.recipe_increment_quantity + (0 if {F} else existing_ref["recipe_quantity"])'),
 "refscale": (SL, "            base_ref.recipe_scale += to_ref.recipe_scale", "            base_ref.recipe_scale += 0 if {F} else to_ref.recipe_scale"),
 "restoreup": (SL, "            elif list_ref.recipe_quantity < recipe_scale:", "            elif list_ref.recipe_quantity < recipe_scale and not {F}:"),
 "asset": (RS, "            copytree(\n                old_service.dir_data,", "            {F} or copytree(\n                old_service.dir_data,"),
}
# the rule of the spec that each fault breaks
IMP, ADD, UNC = "An imported recipe belongs to the importer, whatever the source says", "Adding recipes puts their ingredients on the list", "A list shows a recipe while unchecked items draw on it"
RULE = {"alias": "An alias stands for its food or unit when text is matched", "abbr": "An alias stands for its food or unit when text is matched", "org": IMP, "catid": IMP, "foodid": IMP, "unitid": IMP, "camel": IMP, "taken": "Importing a recipe exported from Mealie",
 "extras": "Extras are kept as they were written", "public": "Whether an imported recipe is public follows the importing household", "notif": "One action sends at most one notification", "scope": "Groups and households are isolated", "order": "The order a household gave its meals stays",
 "copyown": "A copy takes every member's entries", "weekend": "Copying moves every entry by the same number of days", "rated": "Deleting a recipe or a user takes their additions along", "comments": "Deleting a recipe or a user takes their additions along", "events": "Deleting a recipe or a user takes their additions along", "meals": "Deleting a recipe or a user removes their entries", "checked": UNC, "restore": UNC, "restoreup": UNC,
 "conv": "Merging adds up quantities and keeps the item already there", "onhand": "A household marks the foods it has on hand", "nested": "A recipe used as an ingredient contributes its own ingredients", "addtwice": ADD, "refscale": ADD,
 "cycle": "A recipe as an ingredient of another", "refs": "Saving changes to a recipe", "steps": "Links in steps point at the copy", "asset": "Duplicating a recipe", "slugs": "Saving a recipe finds or creates its organizers in the group", "seed": "Random order needs a seed"}


def plant(root):
    """Returns the faults whose place is gone"""
    root = Path(root) / "mealie"; (root / "_fault.py").write_text(HELP); gone = []
    for k, (f, a, b) in M.items():
        p = root / f; t = p.read_text()
        if k == "public":
            t2 = re.sub(r"(def _apply_household_visibility\(.*?\n        \"\"\"\n)", lambda m: m[1] + f"        if {F(k)}: return\n", t, count=1, flags=re.S); ok = t2 != t
        else: ok = t.count(a) == 1; t2 = t.replace(a, b.replace("{F}", F(k)))
        if ok: p.write_text(t2)
        else: gone.append((k, t.count(a)))
    return gone


IMPORTED = {"rated", "comments", "events", "meals"}
def killers(inside, root, log, only=None, slots=4, known=()):
    """{fault: [tests that notice it]} by running, for each, the tests that got to its place. inside(cmd, timeout) runs a command in the checkout"""
    import collections, concurrent.futures as cf, json, subprocess
    from xml.etree import ElementTree as E
    root = Path(root); reach = collections.defaultdict(set)
    for l in Path(log).read_text().split("\n"):
        if "\t" in l: k, t = l.split("\t", 1); reach[k].add(re.sub(r" \((setup|call|teardown)\)$", "", t))
    # what fails without any fault proves nothing, and with -x it would hide the test that does
    NOT = " and ".join(f"not {n}" for n in sorted({x.split('[')[0] for x in known} | {"test_init_superuser"})); out = {}
    def one(k):
        t = sorted(x for x in reach[k] if x != "import" and x.split("::")[-1] not in known and "::test_init_superuser" not in x)
        if k in IMPORTED:
            t = subprocess.run("grep -rlE 'admin_users_item_id|users_self_(favorites|ratings)|users_id_(favorites|ratings)|delete_user|recipe.*delete|delete.*recipe' tests --include='test_*.py'", shell=True, cwd=root, capture_output=True, text=True).stdout.split()
        if not t: return k, []
        names = root / f".f_{k}.args"; names.write_text("\n".join(t)); x = root / f".f_{k}.xml"; x.unlink(missing_ok=True)
        inside(f"PYTEST_XDIST_WORKER=f{k} FAULT={k} timeout 600 uv run --frozen pytest -q @.f_{k}.args -p no:cacheprovider -p no:logging --tb=no -x -k \"{NOT}\" -n 0 --junitxml=.f_{k}.xml >/dev/null 2>&1", 700)
        bad = ["?"]
        if x.exists(): bad = sorted({c.get("classname").split(".")[-1] + "::" + c.get("name").split("[")[0] for c in E.parse(x).iter("testcase") if c.find("failure") is not None or c.find("error") is not None} - {"test_admin_user_actions::test_init_superuser"})  # that one needs the whole suite before it
        names.unlink(); x.unlink(missing_ok=True); return k, bad
    with cf.ThreadPoolExecutor(slots) as p:
        for k, b in p.map(one, only or list(M)): out[k] = b
    return out, {k: len(v) for k, v in reach.items()}


def failed(xml):
    from xml.etree import ElementTree as E
    if not Path(xml).exists(): return ["no result"], 0
    c = list(E.parse(xml).iter("testcase")); return sorted({x.get("name") for x in c if x.find("failure") is not None or x.find("error") is not None}), len(c)
