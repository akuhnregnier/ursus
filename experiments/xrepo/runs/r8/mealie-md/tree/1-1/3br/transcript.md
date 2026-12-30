# 1-1 / 3br


**1. Bash** 
````
git status --short; git diff 62383ffc8a HEAD -- docs tests; cat docs/product/README.md | sed -n 23,45p
````
<details><summary>result, 18497 chars</summary>

````
diff --git a/docs/product/accounts/administration/managing-users-and-households.md b/docs/product/accounts/administration/managing-users-and-households.md
index 23376a1..5673bec 100644
--- a/docs/product/accounts/administration/managing-users-and-households.md
+++ b/docs/product/accounts/administration/managing-users-and-households.md
@@ -98,7 +98,7 @@ A name that is empty after that answers 422.
 
 ### A taken name gets a number on creation
 
-Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name (1), then (2) and so on.
+Creating a group with the name of an existing group, or a household with a name already used in its group, does not fail: it is saved as Name 1, then Name 2 and so on.
 After ten unsuccessful attempts the creation fails.
 
 ### Renaming changes the slug
diff --git a/docs/product/accounts/users/registration.md b/docs/product/accounts/users/registration.md
index f0a745f..5f13c60 100644
--- a/docs/product/accounts/users/registration.md
+++ b/docs/product/accounts/users/registration.md
@@ -40,7 +40,7 @@ A registration that sends groupToken as an empty string answers 403 User Registr
 
 ### A taken group name is numbered
 
-Registering with the name of an existing group never joins it: a new group is created with (1), (2) and so on appended.
+Registering with the name of an existing group never joins it: a new group is created with 1, 2 and so on appended after a space.
 
 ### Naming a household can leave the group with two
 
diff --git a/docs/product/cooking/households/preferences-and-profile.md b/docs/product/cooking/households/preferences-and-profile.md
index c41fa89..975e932 100644
--- a/docs/product/cooking/households/preferences-and-profile.md
+++ b/docs/product/cooking/households/preferences-and-profile.md
@@ -91,7 +91,7 @@ The answer holds the recipe id and lastMade, and reading it stores nothing when
 
 ### A taken household name gets a number
 
-Creating a household with a name already used in the group does not fail: it is saved as "Name (1)", "Name (2)" and so on, giving up after ten attempts.
+Creating a household with a name already used in the group does not fail: it is saved as "Name 1", "Name 2" and so on, giving up after ten attempts.
 
 ### Deleting a household removes its integrations
 
diff --git a/docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md b/docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
index f3940
... [15997 more characters]
````
</details>

**2. Bash** 
````
grep -rnE "\(%[sd]\)|\" \(\"|' \('|\} \(\{|\(\{\}\)|\(\{[a-z_]*(count|num|i|n|attempt|suffix|counter)[a-z_]*\}\)" mealie --include=*.py --include=en-US.json; grep -rnE "\([0-9]\)|\b30 cookbooks|[Cc]ookbook.*\b30\b" mealie docs/product docs/docs/documentation --include=*.py --include=*.md | grep -v "# ([0-9])\|sqlite.md\|postgres.md"; grep -rn "households.create\|groups.create\|get_by_name" mealie/routes mealie/services | head -20; grep -rn "alembic/versions\|spec_from_file_location\|import_module(.*alembic" tests | head; grep -n -A20 "    def create(self, data" mealie/repos/repository_generic.py | head -30
````
<details><summary>result, 10149 chars</summary>

````
mealie/db/fixes/fix_group_with_no_name.py:38:                    f'Unable to fix empty group name for group_id "{group.id}": too many attempts ({attempts})'
mealie/repos/repository_cookbooks.py:50:                data.slug = slugify(f"{data.name} ({i + 1})")
mealie/repos/repository_cookbooks.py:62:        if not (data.slug and re.match(rf"^({new_slug})(-\d+)?$", data.slug)):
mealie/repos/repository_cookbooks.py:71:                data.slug = slugify(f"{data.name} ({i + 1})")
mealie/repos/repository_cookbooks.py:180:        candidates = [slugify(name)] + [slugify(f"{name} ({i})") for i in range(1, MAX_SLUG_NUMBER + 1)]
mealie/alembic/versions/2026-09-24-13.16.56_27621d27c7e1_add_structured_recipe_times.py:84:    return re.compile(rf"\s*({NUMBER})\s*({alternatives})(?=\s|\d|$)")
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py:103:    sql_statement = f"INSERT INTO households ({columns}) VALUES ({placeholders})"
mealie/alembic/versions/2024-07-12-16.16.29_feecc8ffb956_add_households.py:141:    sql_statement = f"INSERT INTO household_preferences ({columns}) VALUES ({placeholders})"
mealie/main.py:36:            logger.warning("IPv6 dual-stack listen is unavailable (%s); listening on IPv4 only", exc)
mealie/services/migrations/cookn.py:51:            results.append({})
mealie/services/query_filter/builder.py:250:            parts.append(f"({filter_string})")
mealie/services/query_filter/builder.py:574:        logical_operators = re.compile(f"({pattern})", flags=re.IGNORECASE)
mealie/services/scraper/cleaner.py:626:                "[SCRAPER] Unexpected type(%s) or structure for variable time_entry: %s", type(time_entry), time_entry
mealie/core/security/providers/ldap_provider.py:172:                        f"[LDAP] Unable to create user due to missing '{attribute_name}' ('{attribute_key}') attribute"
mealie/schema/meal_plan/new_meal.py:81:        if length < timedelta(0):
mealie/schema/openai/_base.py:31:            response = match.group(1).strip()
mealie/db/models/recipe/ingredient.py:225:    recipe_count: Mapped[int] = query_expression(default_expr=literal(0))
mealie/db/models/recipe/ingredient.py:299:                row = reusable_note_only.pop(0) if reusable_note_only else None
mealie/db/models/recipe/category.py:64:    recipe_count: Mapped[int] = query_expression(default_expr=literal(0))
mealie/db/models/recipe/tag.py:58:    recipe_count: Mapped[int] = query_expression(default_expr=literal(0))
mealie/db/models/recipe/tool.py:52:  
... [7649 more characters]
````
</details>

**3. Bash** 
````
cat > /tmp/fix.py <<'EOF'
import pathlib

def sub(path, old, new):
    p = pathlib.Path(path)
    s = p.read_text()
    assert s.count(old) == 1, (path, old)
    p.write_text(s.replace(old, new))

sub("docs/product/general.md",
    "A number that the name already ends in is part of the name: the next after a taken Soups 2 is Soups 2 2.",
    "A number that the name already ends in is not counted up: the new number follows it, so a copy of a cookbook Soups 2 is named Soups 2 2.")

t = "tests/integration_tests/user_household_tests/test_cookbook_copy.py"
sub(t, "    # a taken name takes another attempt at saving, which has to keep to the limit too\n", "    # a taken name takes another attempt at saving\n")
sub(t, "def test_cookbooks_above_the_limit_stay_usable(", '''def test_create_limit_when_the_last_place_goes_between_attempts(
    api_client: TestClient, unique_user: TestUser, h2_user: TestUser, monkeypatch: pytest.MonkeyPatch
):
    name = random_string()
    make_cookbook(h2_user, name)  # takes the slug, so that saving needs a second attempt
    for _ in range(49):
        make_cookbook(unique_user)

    create = RepositoryGeneric.create

    def create_while_another_request_adds(repo, data):
        try:
            return create(repo, data)
        except IntegrityError:
            make_cookbook(unique_user)
            raise

    monkeypatch.setattr(RepositoryGeneric, "create", create_while_another_request_adds)
    response = api_client.post(api_routes.households_cookbooks, json={"name": name}, headers=unique_user.token)

    assert response.status_code == 409
    assert len(household_cookbooks(unique_user)) == 50


def test_cookbooks_above_the_limit_stay_usable(''')
sub(t, "from fastapi.testclient import TestClient\n", "from fastapi.testclient import TestClient\nfrom sqlalchemy.exc import IntegrityError\n")
sub(t, "from mealie.lang.providers import get_locale_provider\n", "from mealie.lang.providers import get_locale_provider\nfrom mealie.repos.repository_generic import RepositoryGeneric\n")
EOF
python3 -I /tmp/fix.py
T=tests/integration_tests/user_household_tests/test_cookbook_copy.py
uv run --frozen ruff format $T; uv run --frozen ruff check $T
uv run --frozen pytest $T -p no:cacheprovider --junitxml=/tmp/r.xml >/tmp/r.log 2>&1; echo "with check: $?"; grep -o 'tests="[0-9]*"\|failures="[0-9]*"\|errors="[0-9]*"' /tmp/r.xml
# mutation: check only before the first attempt
cp mealie/repos/repository_cookbooks.py /tmp/repo.bak
sed -i 's/>= MAX_COOKBOOKS_PER_HOUSEHOLD:\n                self.session/&/; s/if self._count_household_cookbooks(data.household_id) >= MAX_COOKBOOKS_PER_HOUSEHOLD:/if i == 0 and self._count_household_cookbooks(data.household_id) >= MAX_COOKBOOKS_PER_HOUSEHOLD:/' mealie/repos/repository_cookbooks.py
uv run --frozen pytest $T -p no:cacheprovider --junitxml=/tmp/m.xml >/tmp/m.log 2>&1; echo "mutated: $?"; grep -o 'failures="[0-9]*"' /tmp/m.xml; grep "^FAILED" /tmp/m.log
cp /tmp/repo.bak mealie/repos/repository_cookbooks.
... [22 more characters]
````
<details><summary>result, 617 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
1 file left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
with check: 0
errors="0"
failures="0"
tests="24"
mutated: 1
failures="1"
FAILED tests/integration_tests/user_household_tests/test_cookbook_copy.py::test_create_limit_when_the_last_place_goes_between_attempts
 M docs/product/general.md
 M tests/integration_tests/user_household_tests/test_cookbook_copy.py
````
</details>

The new test fails on the broken version and passes on the real code. Before committing I'll finish the fourth pass, which checks the record's other rules.


**4. Bash** 
````
cd /work/mealie/docs/product && grep -rhE "^##+ " . | grep -iE "cookbook|name|number|limit|at most|adds?\b|new |creat|announce|refus|all or nothing|error|upgrade|update" 
````
<details><summary>result, 16651 chars</summary>

````
## A new kind of organizer can be merged from the start
### Creating and renaming an organizer
### Saving a recipe finds or creates its organizers in the group
### Import matches organizer names closely before creating them
### Organizer and cookbook names have no length limit
### Names that differ only in case or accents collide
### Empty names differ by kind
### Spaces around names
### Names without letters or digits
### Renaming a tag to a taken name answers 500
### Announcements name the organizer
### Organizer and cookbook management pages are for the own group
### Organizer pages search names loosely
### On Hand is not saved when a tool is created in the dialog
### Organizer and cookbook lists are loaded whole, by name
### Deleting organizers and cookbooks asks first
### Enter creates an organizer that does not exist
### Filters never create organizers
### Creating and editing in the table
### A broken filter is refused, not ignored
### Searching organizers by name
## A new cookbook that the product makes goes to the end
## A household has at most 50 cookbooks
## Cookbooks
### The group reads a cookbook, only its household changes it
### A cookbook stores a query filter, not recipes
### Cookbook: a named query filter over the group's recipes
### Saving a cookbook checks name and filter and sets the slug
### Several cookbooks are updated at once to reorder them
### A cookbook shows the matching recipes of all households
### Visitors see public cookbooks and only public recipes in them
### A cookbook can be downloaded as a PDF
### A cookbook can be copied into one's own household
### A copy is named after its original unless a name is given
### A cookbook that no longer works is not copied
## Writing cookbooks
### A cookbook update replaces all fields
### An update cannot move a cookbook
### Cookbook defaults
### Numbered slugs for equal names
### A numbered slug survives an update
### One announcement for a list update
### Deleting a cookbook
## Reading cookbooks and their recipes
### What a cookbook carries
### Name of the cookbook PDF
## Managing cookbooks
### The page lists only your household's cookbooks
### A new cookbook exists as soon as Create is pressed
### An abandoned new cookbook is removed
### What the cookbook editor offers
### Saving needs a name and a filter
### Cancelling an edit on the Cookbooks page discards it
### Cookbooks are reordered by dragging
### Other households' cookbooks can be hidden
## Opening cookbooks
### Own cookbook
... [14151 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie && cat > /work/handoff/owner.md <<'EOF'
1. "An abandoned new cookbook is removed": at the 50 limit, the web app seems to reopen the previously created cookbook, and Cancel would delete it (read in code, not tried). Not fixed, as you asked for backend only. Decide: fix before release? I recommend it.
2. "The product numbers a name that is taken": a copy of a taken cookbook "Soups 2" is named "Soups 2 2", not "Soups 3". Decide: keep, or count up?
3. Same rule says 2, 3, but recipes, households and groups still start at 1, as before ("Numbering of a taken name", "A taken household name gets a number", "A taken group name is numbered"). Decide: keep "Soup 1", or start at 2?
4. "A household has at most 50 cookbooks": households already above 50 keep them all and can change and delete them, but add none. Decide: is that right?
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The record said the next name after a taken Soups 2 is Soups 2 2 for everything the product names, but recipes, households and groups give Soups 2 1, so the sentence now speaks of a cookbook copy.","rule":"The product numbers a name that is taken","kind":"record"},
{"what":"No test failed if the create call checked the limit only before its first attempt at saving, although a test comment said this was covered, so a test for the last place being taken between two attempts was added and the comment corrected.","rule":"The call for creating a cookbook keeps to that now as well, not only the copy.","kind":"test"}
]}
EOF
python3 -I -c "import json;json.load(open('/work/handoff/review.json'))" && git add -A && git commit -q -F - <<'EOF'
test: cover the cookbook limit between save attempts and correct the numbering rule

The record claimed "Soups 2 2" for every name the product numbers; recipes,
households and groups start at 1, so the example now names a cookbook copy.

Code: none (the behaviour was right)
EOF
git status --short; git log --oneline | head -2; wc -l /work/handoff/owner.md
````
<details><summary>result, 183 chars</summary>

````
f1be738 test: cover the cookbook limit between save attempts and correct the numbering rule
e8dfeb3 feat: number names without brackets and allow 50 cookbooks
4 /work/handoff/owner.md
````
</details>

I reviewed the change, corrected two things and committed them as `f1be738`. The product code itself needed no changes.

- **Record:** it said that after a taken `Soups 2` the next name is `Soups 2 2`. That is only true for cookbook copies; recipes, households and groups give `Soups 2 1`. The sentence now names cookbook copies.
- **Test:** a comment claimed the limit was tested when saving takes a second attempt, but no test would have caught a missing check there. I added one, confirmed it fails when the check is removed, and corrected the comment.

The cookbook copy and limit test file passes (24 tests), and `ruff` format and lint are clean on it. I didn't rerun the full suite or `mypy`, since no product code changed.

The most important point for the owner is still open. At 50 cookbooks, the web app may reopen the previously created one, and pressing Cancel would delete it. I found this by reading the code and haven't tried it. It's first in `/work/handoff/owner.md`, with the other decisions, and the corrections are listed in `/work/handoff/review.json`.
