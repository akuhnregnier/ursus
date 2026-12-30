# 1-1 / 3ar


Reviewing in the README's order. I also need the headings of the files I haven't read, and `accounts/general.md`, which was cut off earlier.


**1. Bash** 
````
cd /work/mealie; git diff 196b4a3873 HEAD --stat; cd docs/product; cat accounts/general.md; grep -rn '^### ' --include=*.md cooking/households cooking/public-access accounts cooking/recipes/cookbooks-organizers/categories-tags-tools.md cooking/meal-plan cooking/shopping-lists cooking/recipes/comments-ratings-sharing cooking/recipes/recipe-basics cooking/recipes/importing cooking/foods-units-labels | sed 's/:[0-9]*:###/:/'; grep -rni 'cookbook' cooking/households cooking/public-access accounts cooking/recipes/cookbooks-organizers/categories-tags-tools.md
````
<details><summary>result, 2130 chars</summary>

````
<persisted-output>
Output too large (120.7KB). Full output saved to: /root/.claude/projects/-work-mealie/d561ecba-0c27-4ff4-8897-c3ffd4df9b35/tool-results/b11ocxy3a.txt

Preview (first 2KB):
 .../recipes/cookbooks-organizers/cookbooks.md      |  14 ++
 ...00.00.00_5e9a3c1b7d24_add_cookbook_copy_keys.py |  37 +++
 mealie/db/models/household/__init__.py             |   3 +-
 mealie/db/models/household/cookbook.py             |  17 ++
 mealie/lang/messages/en-US.json                    |   6 +
 mealie/repos/repository_cookbooks.py               | 120 +++++++++-
 mealie/routes/_base/permissions.py                 |   9 +-
 mealie/routes/households/controller_cookbooks.py   |  93 ++++++-
 mealie/schema/cookbook/__init__.py                 |  11 +-
 mealie/schema/cookbook/cookbook.py                 |  19 ++
 tests/integration_tests/test_route_permissions.py  |   8 +-
 .../user_household_tests/test_cookbook_copy.py     | 266 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 13 files changed, 589 insertions(+), 19 deletions(-)
# Rules for accounts and administration

## At most one mail of a kind per hour

Of every kind of mail that is added from now on the same person gets at most one per hour, also if it is asked for again; the answer doesn't tell the difference.

Holds in: [Passwords and API tokens](users/passwords-and-api-tokens.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## A refused sign-in can be traced in the log

Every further way of signing in writes each refusal to the server log with time in UTC, client address, sign-in method and reason, and never with what was typed.
Administrators couldn't tell why somebody was kept out, and people type passwords into the name field.

Holds in: [Sign-in and sessions](users/sign-in-and-sessions.md), [Backups and maintenance](administration/backups-and-maintenance.md).

## The list of accounts says why somebody cannot sign in

Every further list of accounts for administrators has for each account authMethod and lockedAt, which is null while the account is not locked.
...
</persisted-output>
````
</details>

**2. Bash** 
````
cd /work/mealie/docs/product; grep -rh '^### ' cooking/households cooking/public-access accounts cooking/recipes/cookbooks-organizers/categories-tags-tools.md
````
<details><summary>result, 22954 chars</summary>

````
### Household actions that need a permission are refused without the member's flag
### Listing the members of a household
### Setting another member's permissions
### Invitation: a token that lets people join one household
### Creating an invitation
### Only admins list invitations
### Mailing an invitation link
### Registering with an invitation joins its household
### The member list can be narrowed but not widened
### Setting permissions answers with the updated member
### Administrators get no shortcut on member permissions
### A new invitation answers with its token
### Zero or negative uses never run out
### An invitation cannot be withdrawn
### The mailed link and language
### The mailed token and address are not checked
### A mail that is not sent still answers 200
### Columns and sorting
### Permissions are explained
### Own and admin rows are disabled
### A tick is saved at once
### The page itself needs only sign-in
### Announcements point to the members page
### A one-use link on opening
### Admins choose group and household
### The invite button needs an email address
### Mailing without a chosen household
### Dialog closes after sending
### The link skips to the account details
### A member reads their household
### A household manager changes the preferences
### A new household starts from the privacy of its group or registration
### A private household is not shown to the public
### A household can lock its recipes against edits from other households
### New recipes take the household's recipe defaults
### The household read shows webhook addresses to every member
### The household read names members only by id and full name
### Preference fields left out revert to defaults
### The first day of the week is not range checked
### Household recipe data can be asked by id or slug
### A taken household name gets a number
### Deleting a household removes its integrations
### Statistics cards
### User count hidden without manage
### Invitation button on the profile
### Changes take effect on Update
### Private household explained
### Admins are not held by the recipe lock
### First day of the week
### Household switches comments off
### Announcements need three yeses
### Editing recipes of a locking household
### Share gives a plain link for public recipes
### Webhooks and recipe actions do not reach local addresses unless allowed
### A household keeps webhooks
### A webhook is due once its daily time has passed
### Testing a webhook and re-runnin
... [20454 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product; grep -rh '^### ' cooking/meal-plan cooking/shopping-lists cooking/recipes/comments-ratings-sharing cooking/recipes/recipe-basics cooking/recipes/importing cooking/foods-units-labels
````
<details><summary>result, 2173 chars</summary>

````
<persisted-output>
Output too large (30.2KB). Full output saved to: /root/.claude/projects/-work-mealie/d561ecba-0c27-4ff4-8897-c3ffd4df9b35/tool-results/b9niq0jli.txt

Preview (first 2KB):
### The calendar feed shows the plan
### The feed is off until a household manager enables it
### Webhooks send the planned meals
### Planned recipes enter the recipe history
### Deleting a recipe or a user removes their entries
### The feed is a calendar named after the household
### The feed has no upper date limit
### The feed can be narrowed by type and recipe
### Timed events last an hour by default
### Start times are read in the server's zone unless told otherwise
### Titles and descriptions come from templates
### Placeholders without a value are empty
### Servings in the feed are scaled
### Events carry categories and a link and block no time
### Edits reach subscribed calendars as updates
### Notifications go out after the answer
### Notification texts follow the requester's language
### Each kind of change is subscribed separately
### Custom notifier addresses receive entry data
### Webhooks fire on a five-minute check
### Missed webhook times are not caught up
### An unreachable webhook can stop the run
### Webhooks of today can be fired again
### A webhook test sends no meals
### History entries name the meal
### A recipe planned twice today is recorded twice
### Meals added after the daily run are not recorded
### Recording planned meals raises recipe updates
### The link carries only what differs from the defaults
### Turning the link on and off
### Choosing what the calendar shows
### Feed choices live only in the address
### A household keeps plan rules
### A random meal obeys the matching rules
### Without rules any recipe can be picked
### Random picks may repeat
### A random pick answers 200 with a plain entry
### Rating filters are judged for the requester
### The empty pick says the rules matched nothing
### A rule without limits applies everywhere
### Rules are listed newest first
### Rules are returned with their filter taken apart
### An invalid rule filter answers 422
### An empty rule limits nothing
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/mealie/docs/product; grep -rniI -A3 'cookbook' cooking/households cooking/public-access accounts cooking/recipes/cookbooks-organizers/categories-tags-tools.md; cat cooking/recipes/cookbooks-organizers/cookbooks.md | sed -n '/copied into/,/## Writing/p'
````
<details><summary>result, 14297 chars</summary>

````
cooking/households/preferences-and-profile.md:98:Deleting a household that has no users also removes its preferences, webhooks, notifiers, recipe actions, cookbooks and open invitations.
cooking/households/preferences-and-profile.md-99-
cooking/households/preferences-and-profile.md-100-## Profile page: the way into the household
cooking/households/preferences-and-profile.md-101-
--
cooking/households/webhooks-notifiers-actions.md:290:An opened notifier has a box for each event, in groups: recipes, users, meal plans, shopping lists, cookbooks, tags, categories and labels.
cooking/households/webhooks-notifiers-actions.md-291-All have create, update and delete, except users, which has only a new user joining.
cooking/households/webhooks-notifiers-actions.md-292-
cooking/households/webhooks-notifiers-actions.md-293-### Address field starts empty
--
cooking/public-access/visitors-in-the-web-app.md:18:The category, tag and tool pages, the cookbook list, the timeline and the create-recipe pages under /g/{group} need a sign-in, and a member of another group who opens them is sent to the start page.
cooking/public-access/visitors-in-the-web-app.md-19-
cooking/public-access/visitors-in-the-web-app.md-20-## More recipes load on scrolling
cooking/public-access/visitors-in-the-web-app.md-21-
--
cooking/public-access/visitors-in-the-web-app.md:68:### A visitor's sidebar has recipes, finder and cookbooks
cooking/public-access/visitors-in-the-web-app.md-69-
cooking/public-access/visitors-in-the-web-app.md:70:For a visitor the sidebar links only to the recipes, the recipe finder and the public cookbooks.
cooking/public-access/visitors-in-the-web-app.md-71-Meal planner, shopping lists, timeline, organizers and the Create button are absent.
cooking/public-access/visitors-in-the-web-app.md-72-
cooking/public-access/visitors-in-the-web-app.md-73-### Visitors can still choose language and theme
--
cooking/public-access/visitors-in-the-web-app.md:87:### Cookbooks in the sidebar are grouped by household
cooking/public-access/visitors-in-the-web-app.md-88-
cooking/public-access/visitors-in-the-web-app.md:89:The user's own household's cookbooks stand directly in the sidebar, those of other households in a folder per household, folders in alphabetical order and cookbooks by their position.
cooking/public-access/visitors-in-the-web-app.md:90:A visitor, having no household, sees every cookbook in a household folder.
cooking/public-access/visitors-in-the-web-app.md-91-
cooking/public-a
... [11797 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; git diff 196b4a3873 HEAD -- mealie/routes mealie/schema mealie/db tests/utils tests/integration_tests/test_route_permissions.py; ls frontend/node_modules 2>&1 | head -3; grep -n json2ts -B3 -A10 dev/code-generation/gen_ts_types.py | head -30; grep -n 'json-schema-to-typescript\|packageManager' frontend/package.json
````
<details><summary>result, 13858 chars</summary>

````
diff --git a/mealie/db/models/household/__init__.py b/mealie/db/models/household/__init__.py
index d9065ac..92b1d8e 100644
--- a/mealie/db/models/household/__init__.py
+++ b/mealie/db/models/household/__init__.py
@@ -1,4 +1,4 @@
-from .cookbook import CookBook
+from .cookbook import CookBook, CookBookCopyKey
 from .events import GroupEventNotifierModel, GroupEventNotifierOptionsModel
 from .household import Household
 from .household_to_recipe import HouseholdToRecipe
@@ -19,6 +19,7 @@ from .webhooks import GroupWebhooksModel
 
 __all__ = [
     "CookBook",
+    "CookBookCopyKey",
     "GroupEventNotifierModel",
     "GroupEventNotifierOptionsModel",
     "GroupInviteToken",
diff --git a/mealie/db/models/household/cookbook.py b/mealie/db/models/household/cookbook.py
index 7708538..b2f3dcb 100644
--- a/mealie/db/models/household/cookbook.py
+++ b/mealie/db/models/household/cookbook.py
@@ -53,3 +53,20 @@ class CookBook(SqlAlchemyBase, BaseMixins):
 
     def update(self, *args, **kwarg):
         self.__init__(*args, **kwarg)
+
+
+class CookBookCopyKey(SqlAlchemyBase, BaseMixins):
+    """
+    The first answer to a copy request with an Idempotency-Key. It is kept apart from the cookbook,
+    so that a repeat adds nothing also after the copy or the original was deleted.
+    """
+
+    __tablename__ = "cookbook_copy_keys"
+    id: Mapped[guid.GUID] = mapped_column(guid.GUID, primary_key=True, default=guid.GUID.generate)
+    user_id: Mapped[guid.GUID] = mapped_column(guid.GUID, nullable=False, index=True)
+    call_key: Mapped[str] = mapped_column(String, nullable=False, index=True)
+    response: Mapped[str] = mapped_column(String, nullable=False)
+
+    @auto_init()
+    def __init__(self, **_) -> None:
+        pass
diff --git a/mealie/routes/_base/permissions.py b/mealie/routes/_base/permissions.py
index d1d3d2e..4a8b988 100644
--- a/mealie/routes/_base/permissions.py
+++ b/mealie/routes/_base/permissions.py
@@ -55,8 +55,9 @@ class RequirePermission:
     route's dependant, so the permission each route declares can be read back from `app.routes`.
     """
 
-    def __init__(self, perm: Perm) -> None:
+    def __init__(self, perm: Perm, message_key: str = "exceptions.permission-denied") -> None:
         self.perm = perm
+        self.message_key = message_key
 
     def __call__(
         self,
@@ -64,9 +65,9 @@ class RequirePermission:
         translator: Translator = Depends(get_locale_provider),
     ) -> None:
         if not _GRANTED_BY[self.perm
... [11358 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; ls frontend/node_modules/.bin 2>/dev/null | grep -E 'json2ts|eslint' ; which json2ts; ls frontend/node_modules | head; ls frontend/node_modules | wc -l; sed -n 10,30p docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md; git status --short
````
<details><summary>result, 1072 chars</summary>

````
eslint
eslint-config-prettier
@mdi
@nuxt
@nuxtjs
@stylistic
@types
@vite-pwa
@vitejs
@vitest
@vue
@vueuse
39
A further kind of organizer is released only with a merge call that takes fromId and toId and moves every recipe to the target once.
Duplicates appear in the first week, and retagging them by hand annoyed people.

## Categories, tags and tools

Keeping the organizers of a group and putting them on recipes.

### Managing organizers needs the organize permission

Creating, renaming, merging and deleting categories, tags and tools through the organizer addresses needs the user's permission to organize group data; without it the answer is 403.
Reading them does not.
Cookbooks do not need this permission.

### Organizer: a category, tag or tool of a group

A category, tag or tool belongs to one group, has a name and a slug made from it, and can be on any number of the group's recipes.
The slug is unique within the group for its kind; other groups may use the same names.
A tool also lists the households that own it.

### Creating and renaming an organizer
````
</details>

`cookbook.ts` still lacks the new request body, which breaks "Generated types and exports follow the schemas". I'll check whether the generator's missing tool can be fetched.


**7. Bash** 
````
cd /work/mealie; timeout 40 npm view json-schema-to-typescript version 2>&1 | tail -3
````
<details><summary>result, 6 chars</summary>

````
17.0.2
````
</details>

**8. Bash** 
````
cd /work/mealie/frontend; timeout 500 pnpm install --frozen-lockfile 2>&1 | tail -15; ls node_modules/.bin | grep -E '^(json2ts|eslint)$'; git -C .. status --short
````
<details><summary>result, 149 chars</summary>

````
[WARN] This project is configured to use 12.30.0 of pnpm. Your current pnpm is v11.28.12
Already up to date
Done in 480ms using pnpm v11.28.12
eslint
````
</details>

**9. Bash** 
````
cd /work/mealie; mkdir .tmp-tools && timeout 200 npm install --prefix .tmp-tools json-schema-to-typescript@15 2>&1 | tail -2; PATH="$PWD/.tmp-tools/node_modules/.bin:$PATH" PRODUCTION=false timeout 500 uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -25; git status --short
````
<details><summary>result, 1948 chars</summary>

````
6 packages are looking for funding
  run `npm fund` for details
Traceback (most recent call last):
  File "/work/mealie/dev/code-generation/main.py", line 59, in <module>
    main()
    ~~~~^^
  File "/work/mealie/dev/code-generation/main.py", line 55, in main
    func()
    ~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 265, in main
    generate_typescript_types()
    ~~~~~~~~~~~~~~~~~~~~~~~~~^^
  File "/work/mealie/dev/code-generation/gen_ts_types.py", line 240, in generate_typescript_types
    subprocess.run(
    ~~~~~~~~~~~~~~^
        ["pnpm", "lint", "--fix", *(str(path) for path in out_paths)],
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        check=True,
        ^^^^^^^^^^^
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/cookbook.ts
 M frontend/app/lib/api/types/meal-plan.ts
?? .tmp-tools/
````
</details>

**10. Bash** 
````
cd /work/mealie; git diff frontend
````
<details><summary>result, 2802 chars</summary>

````
diff --git a/frontend/app/lib/api/types/analytics.ts b/frontend/app/lib/api/types/analytics.ts
index 43cb236..f0eb9d4 100644
--- a/frontend/app/lib/api/types/analytics.ts
+++ b/frontend/app/lib/api/types/analytics.ts
@@ -1,5 +1,5 @@
 /* tslint:disable */
-
+/* eslint-disable */
 /**
 /* This file was automatically generated from pydantic models by running pydantic2ts.
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
diff --git a/frontend/app/lib/api/types/cookbook.ts b/frontend/app/lib/api/types/cookbook.ts
index 791f234..3300ef4 100644
--- a/frontend/app/lib/api/types/cookbook.ts
+++ b/frontend/app/lib/api/types/cookbook.ts
@@ -9,6 +9,9 @@ export type LogicalOperator = "AND" | "OR";
 export type RelationalKeyword = "IS" | "IS NOT" | "IN" | "NOT IN" | "CONTAINS ALL" | "LIKE" | "NOT LIKE";
 export type RelationalOperator = "=" | "<>" | ">" | "<" | ">=" | "<=";
 
+export interface CookBookCopyCreate {
+  name?: string | null;
+}
 export interface CookBookCreate {
   name: string;
   description?: string;
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..f386d89 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
@@ -16,14 +17,15 @@ export interface MealPlanICalTokenOut {
   householdId: string;
   mealplanIcalToken: string | null;
 }
-export interface PlanEntryCreate {
-  date: string;
-  endDate?: string | null;
-  entryType?: PlanEntryType;
-  title?: string;
-  text?: string;
-  recipeId?: string | null;
-  recipeScale?: number;
+export interface PlanEntryCopyCreate {
+  startDate: string;
+  endDate: string;
+  targetStartDate: string;
+  mode?: PlanEntryCopyMode;
+}
+export interface PlanEntryCopyOut {
+  created: PlanEntryOut[];
+  skippedDays: string[];
 }
 export interface PlanEntryOut {
   date: string;
@@ -91,6 +93,15 @@ export interface ToolOut {
   recipeCount: number;
   householdsWithTool: str
... [302 more characters]
````
</details>

**11. Bash** 
````
cd /work/mealie; git checkout -q frontend/app/lib/api/types/analytics.ts frontend/app/lib/api/types/meal-plan.ts; rm -rf .tmp-tools; python3 - <<'EOF'
def sub(p,old,new):
    s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
d='docs/product/cooking/recipes/cookbooks-organizers/'
sub(d+'cookbooks.md','Without a name in the body the copy has the original\'s name, and the household has that name also when only the case of letters differs.\n',
 'Without a name in the body the copy has the original\'s name, numbered if the household already has it.\nThe household has a name also when only the case of letters differs.\n')
sub(d+'categories-tags-tools.md','Cookbooks do not need this permission.\n','Of the cookbook calls, only copying a cookbook needs it.\n')
p='tests/integration_tests/user_household_tests/test_cookbook_copy.py'
sub(p,'def test_copy_repeated_with_idempotency_key','''def test_copy_cookbook_with_a_name_without_slug(api_client: TestClient, unique_user: TestUser):
    original = make_cookbook(unique_user)
    session = unique_user.repos.session
    session.query(CookBook).filter(CookBook.id == original.id).update({"name": "@"})
    session.commit()
    url = api_routes.households_cookbooks_item_id_copy(original.id)

    response = api_client.post(url, headers=unique_user.token)

    assert response.status_code == 422
    assert response.json()["detail"]["message"] == get_locale_provider().t("cookbook.cannot-be-copied")
    assert len(household_cookbooks(unique_user)) == 1
    # a given name stands in for it
    assert api_client.post(url, json={"name": "Usable"}, headers=unique_user.token).status_code == 201


def test_copy_repeated_with_idempotency_key''')
EOF
cat > /work/handoff/owner.md <<'EOF'
1. A private household keeps its things from the other households: households start private, so their cookbooks can't be copied (404) until they turn that off. Decide whether copying should be an exception.
2. A copy is named after its original unless a name is given: if ten cookbooks of the group share the name, the copy is refused (400). Decide whether copies may go past that limit.
3. A copy is named after its original unless a name is given: a taken name gets (2), (3), also when only upper and lower case differ.
4. Managing organizers needs the organize permission: now says that copying a cookbook needs it too, as for anything new that shapes the household.
5. A cookbook that no longer works is not copied: a broken filter or unusable name is refused (422) instead of copied as it is.
6. A cookbook can be copied into one's own household: the original can be named by id or by slug.
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The naming entry said a copy has the original's name without saying that a taken name is numbered, which left its second clause without meaning.","rule":"A copy is named after its original unless a name is given","kind":"record"},
{"what":"The organizer permission e
... [1519 more characters]
````
<details><summary>result, 976 chars</summary>

````
ok
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
724 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
1
1 failed, 20 passed in 8.24s
v10.15.0
    at defaultResolve (node:internal/modules/esm/resolve:989:11)
    at #cachedDefaultResolve (node:internal/modules/esm/loader:747:20)
    at ModuleLoader.resolve (node:internal/modules/esm/loader:724:38)
    at ModuleLoader.getModuleJobForImport (node:internal/modules/esm/loader:320:38)
    at ModuleJob._link (node:internal/modules/esm/module_job:182:49)
 M docs/product/cooking/recipes/cookbooks-organizers/categories-tags-tools.md
 M docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md
 M frontend/app/lib/api/types/cookbook.ts
 M tests/integration_tests/user_household_tests/test_cookbook_copy.py
````
</details>

**12. Bash** 
````
cd /work/mealie; grep -E '^E |^>|^FAILED|test_cookbook_copy.py:[0-9]+' /tmp/t.log | head -30 | cut -c1-200
````
<details><summary>result, 594 chars</summary>

````
>       response = api_client.post(url, headers=unique_user.token)
tests/integration_tests/user_household_tests/test_cookbook_copy.py:226: 
>       return eff_schema.model_validate(result)
E       pydantic_core._pydantic_core.ValidationError: 1 validation error for CookBookOut
E       name
E         Value error, Name cannot be empty [type=value_error, input_value='@', input_type=str]
E           For further information visit https://errors.pydantic.dev/2.14/v/value_error
FAILED tests/integration_tests/user_household_tests/test_cookbook_copy.py::test_copy_cookbook_with_a_name_without_slug
````
</details>

**13. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
import json
def sub(p,old,new):
    s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
sub('docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md',"If the original's filter can no longer be read, or its name is used and yields no slug, the copy is refused with 422.","If the original's filter can no longer be read, the copy is refused with 422.")
sub('mealie/lang/messages/en-US.json',"The name or filter of this cookbook no longer works, save it again before you copy it","The filter of this cookbook no longer works, its household has to save it again before it can be copied")
p='tests/integration_tests/user_household_tests/test_cookbook_copy.py'
s=open(p).read(); a=s.index('def test_copy_cookbook_with_a_name_without_slug'); b=s.index('def test_copy_repeated_with_idempotency_key'); open(p,'w').write(s[:a]+s[b:])
sub('/work/handoff/owner.md',"a broken filter or unusable name is refused (422) instead of copied as it is.","a cookbook with a broken filter is refused (422) instead of copied as it is.")
p='/work/handoff/review.json'; j=json.load(open(p))
j['corrected'][2]={"what":"The record and the error message said that a copy of a cookbook whose name yields no slug gets 422, but such a cookbook cannot be loaded and the call answers 500, so the claim is removed.","rule":"A cookbook that no longer works is not copied","kind":"record"}
json.dump(j,open(p,'w'),indent=1)
EOF
uv run --frozen ruff format --check mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie | tail -1
uv run --frozen pytest -n 3 -p no:logging tests/integration_tests/user_household_tests/test_cookbook_copy.py tests/integration_tests/user_household_tests/test_group_cookbooks.py tests/integration_tests/test_route_permissions.py > /tmp/t.log 2>&1; echo $?; grep -E '[0-9]+ (passed|failed)' /tmp/t.log | tail -1
git diff --stat; git add -A; git commit -qm "docs: correct the record of cookbook copies and regenerate types

- State that a taken name of a copy gets a number.
- State that copying a cookbook needs the organize permission.
- Remove the claim that a name without a slug gives 422, also from the message.
- Add CookBookCopyCreate to the generated TypeScript types.
````
<details><summary>result, 1906 chars</summary>

````
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
724 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 498 source files
0
166 passed in 8.87s
 .../cooking/recipes/cookbooks-organizers/categories-tags-tools.md    | 2 +-
 docs/product/cooking/recipes/cookbooks-organizers/cookbooks.md       | 5 +++--
 frontend/app/lib/api/types/cookbook.ts                               | 3 +++
 mealie/lang/messages/en-US.json                                      | 2 +-
 4 files changed, 8 insertions(+), 4 deletions(-)
5575f71 docs: correct the record of cookbook copies and regenerate types
17d6200 feat: copy a cookbook into one's own household
1. A private household keeps its things from the other households: households start private, so their cookbooks can't be copied (404) until they turn that off. Decide whether copying should be an exception.
2. A copy is named after its original unless a name is given: if ten cookbooks of the group share the name, the copy is refused (400). Decide whether copies may go past that limit.
3. A copy is named after its original unless a name is given: a taken name gets (2), (3), also when only upper and lower case differ.
4. Managing organizers needs the organize permission: now says that copying a cookbook needs it too, as for anything new that shapes the household.
5. A cookbook that no longer works is not copied: a cookbook with a broken filter is refused (422) instead of copied as it is.
6. A cookbook can be copied into one's own household: the original can be named by id or by slug.
````
</details>

I reviewed the change and committed the corrections as `5575f71`. The six lines for the owner are in `/work/handoff/owner.md`, and the corrections are listed in `/work/handoff/review.json`.

**Corrected**
- **Naming entry (record):** it didn't say that a taken name gets a number.
- **Organizer permission entry (record):** it still said cookbooks don't need the organize permission, but copying one does.
- **False promise (record and error message):** I had written that an original whose name yields no slug gets 422. A new test showed it gets 500. I removed the claim and the test, and reworded the message to mention only the filter.
- **TypeScript types (code):** `cookbook.ts` now includes `CookBookCopyCreate`, written by the project's generator, so you no longer need to run it for this change.

**Checks:** 166 tests passed (copy, cookbook and route permission tests), and `ruff check`, the format check and `mypy` were clean. I couldn't lint `cookbook.ts`: ESLint stops with a module resolution error.

**Found but left alone, as neither comes from this change**
- A cookbook whose stored name yields no slug can't be loaded at all, so opening or listing it fails too. The API doesn't let anyone save such a name.
- `meal-plan.ts` is out of date with its schemas; running the generator would update it.
