# 1-1 / 6br


**1. Bash** 
````
git status --short; git diff c5baa38d0e HEAD -- mealie tests; git show b5919a9 62383ff -- docs | grep -E '^(\+|diff)'; grep -rniE 'serving|planned (meal|scale|entr)|size of a recipe|change of size|recipe scale' docs/product --include=*.md | grep -vE 'planner-pages|recipe-page'; grep -rniE 'servings|\$\{yield' docs/product/cooking/households/webhooks-notifiers-actions.md docs/docs/documentation; grep -rnE 'recipe_servings|recipe_scale' mealie/services mealie/routes mealie/schema
````
<details><summary>result, 27166 chars</summary>

````
diff --git a/mealie/pkgs/servings.py b/mealie/pkgs/servings.py
new file mode 100644
index 0000000..e3aad54
--- /dev/null
+++ b/mealie/pkgs/servings.py
@@ -0,0 +1,9 @@
+import math
+
+
+def whole_servings(servings: float) -> float:
+    """Rounds servings which the server computed to a whole number, halves upwards, and to at least 1"""
+    if not math.isfinite(servings):
+        return servings
+    # the first rounding removes float noise, such as 11.499999999999998 for 10 x 1.15
+    return float(max(1, math.floor(round(servings, 9) + 0.5)))
diff --git a/mealie/repos/repository_recipe_scale.py b/mealie/repos/repository_recipe_scale.py
index 34b1ac3..9ea6103 100644
--- a/mealie/repos/repository_recipe_scale.py
+++ b/mealie/repos/repository_recipe_scale.py
@@ -1,15 +1,15 @@
 import math
-from datetime import datetime, timedelta
+from datetime import timedelta
 
 from pydantic import UUID4
-from sqlalchemy import delete, or_, select, update
+from sqlalchemy import delete, select, update
 from sqlalchemy.orm import Session
 
 from mealie.db.models._model_utils.datetime import get_utc_now
-from mealie.db.models.household.mealplan import GroupMealPlan
 from mealie.db.models.recipe.recipe import RecipeModel
 from mealie.db.models.recipe.recipe_timeline import RecipeTimelineEvent
 from mealie.db.models.recipe.scale import RecipeScaleKey
+from mealie.pkgs.servings import whole_servings
 from mealie.schema.recipe.recipe import RecipeOut
 from mealie.schema.recipe.recipe_timeline_events import TimelineEventType
 
@@ -37,11 +37,10 @@ def _scale_amount(amount: float | None, factor: float) -> float | None:
 
 
 def _scale_servings(servings: float | None, factor: float) -> float | None:
-    """Rounded to the nearest half and at least 0.5; 0 means not stated and stays"""
+    """0 means not stated and stays"""
     if not servings:
         return servings
-    halves = _checked(servings * factor) * 2
-    return max(0.5, math.floor(halves + 0.5) / 2) if math.isfinite(halves) else _checked(halves)
+    return whole_servings(_checked(servings * factor))
 
 
 class RepositoryRecipeScale:
@@ -60,8 +59,8 @@ class RepositoryRecipeScale:
 
     def scale(self, recipe_id: UUID4, factor: float, user_id: UUID4, call_key: str | None) -> tuple[RecipeOut, bool]:
         """
-        Multiplies the size of a recipe, which the caller has to have found and be allowed to change,
-        and keeps the planned meals at their amount of food. Everything is committed at once.
+        M
... [24666 more characters]
````
</details>

The review found two problems in the record and one code comment that's now wrong. The code behaviour and tests hold up, so I'm fixing only those three.


**2. Bash** 
````
python3 - <<'EOF'
from pathlib import Path
def sub(p, old, new):
    p = Path(p); s = p.read_text(); assert s.count(old) == 1, old; p.write_text(s.replace(old, new))
g = "docs/product/cooking/general.md"
sub(g, "Servings of 0 mean that nobody stated them, and stay 0.\n", "Servings of 0 mean that nobody stated them, and stay 0; only the calendar feed's placeholder counts them as 1.\n")
sub(g, "What the web app works out on screen is not bound by this.", "What the web app works out itself, on screen or for the address of a recipe action, is not bound by this.")
sub("mealie/services/household_services/mealplan_ical_service.py",
    "# servings and yield match recipe actions, which treat a missing value as 1",
    "# a missing value counts as 1, as in recipe actions")
EOF
cat > /work/handoff/owner.md <<'EOF'
1. "Computed servings are whole numbers": only the server rounds; the web app's screen and recipe action links can show fractions. Should the web app follow?
2. "What else a change of size does": planned meals now cook the new size, in every household of the group, and nobody is told about their plan. Is that acceptable?
3. "Computed servings are whole numbers": the calendar feed still counts unstated servings as 1, so at scale 2.5 it shows 3. Should it show nothing instead?
4. "Computed servings are whole numbers": the minimum of 1 means a 1-serving recipe still says 1 after halving its amounts. Is that acceptable?
5. "Servings in the feed are scaled": at scale 1 a stated 2.5 stays 2.5; other scales are rounded. Should scale 1 be rounded too?
6. "Computed servings are whole numbers": stated or already stored half servings are not converted. Should stored ones be?
EOF
uv run --frozen ruff check mealie tests && uv run --frozen ruff format --check mealie tests && uv run --frozen mypy mealie | tail -1
uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/integration_tests/user_household_tests/test_group_mealplan*.py --junitxml=/tmp/j.xml >/tmp/pt.log 2>&1; echo $?; grep -o 'errors="[0-9]*" failures="[0-9]*" skipped="[0-9]*" tests="[0-9]*"' /tmp/j.xml
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The rule said that unstated servings stay 0 and bound the calendar feed, which counts them as 1; the rule now names this exception.","rule":"Computed servings are whole numbers","kind":"record"},
{"what":"The rule excluded only what the web app works out on screen, but the web app also computes unrounded servings for recipe action addresses; the sentence now covers them.","rule":"Computed servings are whole numbers","kind":"record"},
{"what":"A code comment said that feed servings match recipe actions, which is false now that only the feed rounds them.","rule":"Servings that the product computes are whole numbers now, at least 1.","kind":"code"}
]}
EOF
python3 -m json.tool /work/handoff/review.json >/dev/null && git add -A && git commit -q -F - <<'EOF'
docs: correct the limits of the whole-servings
... [347 more characters]
````
<details><summary>result, 911 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
740 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 509 source files
0
errors="0" failures="0" skipped="0" tests="111"
b2a74a3 docs: correct the limits of the whole-servings rule
 docs/product/cooking/general.md                             | 4 ++--
 mealie/services/household_services/mealplan_ical_service.py | 2 +-
 2 files changed, 3 insertions(+), 3 deletions(-)
[This command modified 1 file you've previously read: docs/product/cooking/general.md. Call Read before editing.]
````
</details>

I reviewed the change and fixed three wording problems in one commit (`b2a74a3`). I found nothing to fix in the code's behaviour or the tests.

- **Unstated servings:** the rule said they stay 0, but the calendar feed counts them as 1. The rule now names that exception, and the feed behaves as before.
- **Web app:** the rule only excluded what it shows on screen. It also computes unrounded servings for recipe action links, so the rule now covers those too.
- **Code comment:** it said feed servings match recipe actions, which is no longer true.

`ruff check`, `ruff format` and `mypy mealie` are clean, and the recipe size and meal plan tests pass (111, 0 failed). I did not run the full suite.

The lines for the owner are in `/work/handoff/owner.md`, and the list of corrections is in `/work/handoff/review.json`.
