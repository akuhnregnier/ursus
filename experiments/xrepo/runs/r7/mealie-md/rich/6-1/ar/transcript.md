# 6-1 / ar


**1. Bash** 
````
git log --oneline -3 && git status --short && git diff --stat 9a6a33d07b HEAD && git diff 9a6a33d07b HEAD && ls docs/product && cat docs/product/README.md
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (39.6KB). Full output saved to: /root/.claude/projects/-work-mealie/d8c5f581-5a5e-4980-8967-20a27556f784/tool-results/bppnzcmb2.txt

Preview (first 2KB):
60348f6 feat: change the size of a recipe for good
9a6a33d Initial commit
 docs/product/foods-units-and-labels.md             |   2 +
 docs/product/general.md                            |   5 +-
 docs/product/meal-plan.md                          |   5 +-
 docs/product/recipes.md                            |  17 ++
 docs/product/shopping-lists.md                     |   2 +
 .../what-people-add-to-recipes-and-share-lin.md    |   2 +
 ...9-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py |  39 ++++
 mealie/db/models/server/__init__.py                |   1 +
 mealie/db/models/server/idempotency.py             |  23 ++
 mealie/lang/messages/en-US.json                    |   5 +
 mealie/routes/recipe/recipe_crud_routes.py         |  46 ++++
 mealie/schema/recipe/__init__.py                   |  79 +++----
 mealie/schema/recipe/request_helpers.py            |   4 +
 mealie/services/recipe/recipe_scale_service.py     | 171 +++++++++++++++
 .../user_recipe_tests/test_recipe_scale.py         | 239 +++++++++++++++++++++
 tests/utils/api_routes/__init__.py                 |   5 +
 16 files changed, 603 insertions(+), 42 deletions(-)
diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
index d7567c4..c6b82cc 100644
--- a/docs/product/foods-units-and-labels.md
+++ b/docs/product/foods-units-and-labels.md
@@ -37,6 +37,8 @@ An amount that a person typed stays as typed.
 
 Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
 
+Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
+
 ## Labels made by the product get the neutral colour
 
 A label that the product creates by itself from now on has the colour #959595.
diff --git a/docs/product/general.md b/docs/product/general.md
index 3686850..ced40f4 100644
--- a/docs/product/general.md
+++ b/docs/product/general.md
@@ -48,9 +48,10 @@ Also holds here:
 Groups are completely isolated from each other.
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/d8c5f581-5a5e-4980-8967-20a27556f784/tool-results/bppnzcmb2.txt"
}
````
<details><summary>result, 44059 chars</summary>

````
1	60348f6 feat: change the size of a recipe for good
2	9a6a33d Initial commit
3	 docs/product/foods-units-and-labels.md             |   2 +
4	 docs/product/general.md                            |   5 +-
5	 docs/product/meal-plan.md                          |   5 +-
6	 docs/product/recipes.md                            |  17 ++
7	 docs/product/shopping-lists.md                     |   2 +
8	 .../what-people-add-to-recipes-and-share-lin.md    |   2 +
9	 ...9-00.00.00_7b1d4e9a2c65_add_idempotency_keys.py |  39 ++++
10	 mealie/db/models/server/__init__.py                |   1 +
11	 mealie/db/models/server/idempotency.py             |  23 ++
12	 mealie/lang/messages/en-US.json                    |   5 +
13	 mealie/routes/recipe/recipe_crud_routes.py         |  46 ++++
14	 mealie/schema/recipe/__init__.py                   |  79 +++----
15	 mealie/schema/recipe/request_helpers.py            |   4 +
16	 mealie/services/recipe/recipe_scale_service.py     | 171 +++++++++++++++
17	 .../user_recipe_tests/test_recipe_scale.py         | 239 +++++++++++++++++++++
18	 tests/utils/api_routes/__init__.py                 |   5 +
19	 16 files changed, 603 insertions(+), 42 deletions(-)
20	diff --git a/docs/product/foods-units-and-labels.md b/docs/product/foods-units-and-labels.md
21	index d7567c4..c6b82cc 100644
22	--- a/docs/product/foods-units-and-labels.md
23	+++ b/docs/product/foods-units-and-labels.md
24	@@ -37,6 +37,8 @@ An amount that a person typed stays as typed.
25	 
26	 Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
27	 
28	+Tests: [test_scale_rounds_computed_values](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
29	+
30	 ## Labels made by the product get the neutral colour
31	 
32	 A label that the product creates by itself from now on has the colour #959595.
33	diff --git a/docs/product/general.md b/docs/product/general.md
34	index 3686850..ced40f4 100644
35	--- a/docs/product/general.md
36	+++ b/docs/product/general.md
37	@@ -48,9 +48,10 @@ Also holds here:
38	 Groups are completely isolated from each other.
39	 Households of a group share recipes and organizers; meal plans, shopping lists and integrations are accessible only within their household.
40	 A request never reads or changes what is outside the requester's scope.
41	-The one exception is the meal plan's calendar feed, which whoever holds the household's secret feed address can read.
42	+One exception is the meal plan's calendar feed, which whoever holds
... [41559 more characters]
````
</details>

**3. Bash** 
````
cd /work/mealie/docs/product && wc -c *.md && cat general.md meal-plan.md
````
<details><summary>result, 2112 chars</summary>

````
<persisted-output>
Output too large (63.5KB). Full output saved to: /root/.claude/projects/-work-mealie/d8c5f581-5a5e-4980-8967-20a27556f784/tool-results/byqxzjibp.txt

Preview (first 2KB):
  1915 README.md
 48501 administration-and-scheduled-tasks.md
 54702 cookbooks-and-organizers.md
 53086 foods-units-and-labels.md
  7743 general.md
 63601 getting-recipes-in.md
 55079 households.md
 56876 meal-plan.md
 55562 public-access-and-the-group-s-pages.md
 59316 recipes.md
 54724 shopping-lists.md
 57735 users-and-signing-in.md
 56081 what-people-add-to-recipes-and-share-lin.md
624921 total
# Rules for the whole product

Also holds here:

- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
...
</persisted-output>
````
</details>

**4. Bash** 
````
cat recipes.md
````
<details><summary>result, 2096 chars</summary>

````
<persisted-output>
Output too large (57.9KB). Full output saved to: /root/.claude/projects/-work-mealie/d8c5f581-5a5e-4980-8967-20a27556f784/tool-results/b37exz1cj.txt

Preview (first 2KB):
# Recipes

The recipes of a group: writing them, reading and finding them, and their pictures, files and exports.

Also holds here:

- [A planned meal keeps its amount of food](meal-plan.md#a-planned-meal-keeps-its-amount-of-food)
- [A merged recipe stays planned](meal-plan.md#a-merged-recipe-stays-planned)
- [Planned is not yet cooked](meal-plan.md#planned-is-not-yet-cooked)
- [A recipe that is changed outside the editor shows it in its timeline](what-people-add-to-recipes-and-share-lin.md#a-recipe-that-is-changed-outside-the-editor-shows-it-in-its-timeline)
- [A recipe made from another brings no links and no history](what-people-add-to-recipes-and-share-lin.md#a-recipe-made-from-another-brings-no-links-and-no-history)
- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
- [Section headings stay headings](getting-recipes-in.md#section-headings-stay-headings)
- [Temporary files are removed when the work ends](getting-recipes-in.md#temporary-files-are-removed-when-the-work-ends)
- [Organizers put on many recipes are added](cookbooks-and-organizers.md#organizers-put-on-many-recipes-are-added)
- [Computed amounts have at most three decimal places](foods-units-and-labels.md#computed-amounts-have-at-most-three-decimal-places)
- [Vocabulary changes leave ingredient wording alone](foods-units-and-labels.md#vocabulary-changes-leave-ingredient-wording-alone)
- [No conversion between volume and weight by guess](foods-units-and-labels.md#no-conversion-between-volume-and-weight-by-guess)
- [Ingredients left off are named](shopping-lists.md#ingredients-left-off-are-named)
- [A recipe goes on a list at most 20 times at once](shopping-lists.md#a-recipe-goes-on-a-list-at-most-20-times-at-once)
- [A count matches what one can open](households.md#a-count-matches-what-one-can-open)
...
</persisted-output>
````
</details>

**5. Bash** 
````
grep -n '^##' *.md
````
<details><summary>result, 2190 chars</summary>

````
<persisted-output>
Output too large (133.9KB). Full output saved to: /root/.claude/projects/-work-mealie/d8c5f581-5a5e-4980-8967-20a27556f784/tool-results/b6h1y4rgy.txt

Preview (first 2KB):
README.md:18:## How these files work
administration-and-scheduled-tasks.md:15:## New files for download are named by their time
administration-and-scheduled-tasks.md:20:## What an administrator does to a household is visible there
administration-and-scheduled-tasks.md:24:## A backup is made before the installation is overwritten
administration-and-scheduled-tasks.md:29:## Only one job on the whole installation runs at a time
administration-and-scheduled-tasks.md:34:## Secret settings are shown only as set or not set
administration-and-scheduled-tasks.md:39:## The last administrator stays
administration-and-scheduled-tasks.md:44:## Connection tests answer within 30 seconds
administration-and-scheduled-tasks.md:49:## One bad file does not stop a maintenance action
administration-and-scheduled-tasks.md:54:## The list of accounts says why somebody cannot sign in
administration-and-scheduled-tasks.md:61:## Scheduled messages are not sent late in a heap
administration-and-scheduled-tasks.md:68:## Running a scheduled task twice adds nothing twice
administration-and-scheduled-tasks.md:75:## Maintenance leaves the files of existing recipes
administration-and-scheduled-tasks.md:82:## A failure in one household does not stop a task for the others
administration-and-scheduled-tasks.md:89:## Logs hold no secrets
administration-and-scheduled-tasks.md:96:## An expected problem is not a server error
administration-and-scheduled-tasks.md:103:## Date-times in answers carry their time zone
administration-and-scheduled-tasks.md:110:## Admin pages turn others away
administration-and-scheduled-tasks.md:116:## Server messages appear as notices
administration-and-scheduled-tasks.md:123:## Deleting from a list asks first
administration-and-scheduled-tasks.md:129:## Admin tables show everything at once
administration-and-scheduled-tasks.md:136:## A missing entry is reported as a missing user
administration-and-scheduled-tasks.md:142:## Field errors do not stop saving
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-mealie/d8c5f581-5a5e-4980-8967-20a27556f784/tool-results/byqxzjibp.txt",
 "limit": 150
}
````
<details><summary>result, 10592 chars</summary>

````
1	  1915 README.md
2	 48501 administration-and-scheduled-tasks.md
3	 54702 cookbooks-and-organizers.md
4	 53086 foods-units-and-labels.md
5	  7743 general.md
6	 63601 getting-recipes-in.md
7	 55079 households.md
8	 56876 meal-plan.md
9	 55562 public-access-and-the-group-s-pages.md
10	 59316 recipes.md
11	 54724 shopping-lists.md
12	 57735 users-and-signing-in.md
13	 56081 what-people-add-to-recipes-and-share-lin.md
14	624921 total
15	# Rules for the whole product
16	
17	Also holds here:
18	
19	- [A day is a date without a time](meal-plan.md#a-day-is-a-date-without-a-time)
20	- [Date ranges include both ends](meal-plan.md#date-ranges-include-both-ends)
21	- [A new field that is left out stays as it is](meal-plan.md#a-new-field-that-is-left-out-stays-as-it-is)
22	- [A call that changes several things is all or nothing](meal-plan.md#a-call-that-changes-several-things-is-all-or-nothing)
23	- [Pages neither repeat nor skip](recipes.md#pages-neither-repeat-nor-skip)
24	- [Photos are stored upright and without location](recipes.md#photos-are-stored-upright-and-without-location)
25	- [A removed file is really gone](recipes.md#a-removed-file-is-really-gone)
26	- [Deleting never takes along what somebody else wrote](what-people-add-to-recipes-and-share-lin.md#deleting-never-takes-along-what-somebody-else-wrote)
27	- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
28	- [Spaces alone are no text](what-people-add-to-recipes-and-share-lin.md#spaces-alone-are-no-text)
29	- [What people type loads nothing from elsewhere](what-people-add-to-recipes-and-share-lin.md#what-people-type-loads-nothing-from-elsewhere)
30	- [Secret addresses stay out of logs and messages](what-people-add-to-recipes-and-share-lin.md#secret-addresses-stay-out-of-logs-and-messages)
31	- [Work in the background answers with something to look up](getting-recipes-in.md#work-in-the-background-answers-with-something-to-look-up)
32	- [An uploaded file is judged by its content](getting-recipes-in.md#an-uploaded-file-is-judged-by-its-content)
33	- [Error sentences show nothing of the server's insides](getting-recipes-in.md#error-sentences-show-nothing-of-the-servers-insides)
34	- [There is one filter language](cookbooks-and-organizers.md#there-is-one-filter-language)
35	- [Equal entries keep one order](cookbooks-and-organizers.md#equal-entries-keep-one-order)
36	- [A change to several existing records is all or nothing](cookbooks-and-orga
... [8092 more characters]
````
</details>

**7. Bash** 
````
cat > /tmp/sec.py <<'EOF'
import sys,re
files={}
def sec(f,h):
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('#') and l.lstrip('# ').startswith(h):
            j=i+1
            while j<len(L) and not L[j].startswith('#'): j+=1
            print(f"== {f}: "+'\n'.join(x for x in L[i:j] if x and not x.startswith('Tests:')));return
    print("MISSING",f,h)
for a in sys.argv[1:]:
    f,h=a.split(':',1); sec(f+'.md',h)
EOF
python3 -I /tmp/sec.py "shopping-lists:A repeated request" "shopping-lists:A call for several" "shopping-lists:Times carry" "households:One action sends" "households:Sending out never" "households:A refusal names" "foods-units-and-labels:Computed amounts" "foods-units-and-labels:Servings" "recipes:Servings" "what-people-add-to-recipes-and-share-lin:A recipe that is changed outside" "what-people-add-to-recipes-and-share-lin:A recipe made from another" "what-people-add-to-recipes-and-share-lin:Times are sent" "administration-and-scheduled-tasks:Every stored date-time" "administration-and-scheduled-tasks:Date-times" "administration-and-scheduled-tasks:An expected problem" "administration-and-scheduled-tasks:Logs hold" "getting-recipes-in:Error sentences" "meal-plan:A day is a date" "meal-plan:A call that changes several" "meal-plan:A new field" "meal-plan:A merged recipe" "meal-plan:Planned is not" "recipes:Who may change a recipe" "recipes:Recipe: owned" "recipes:Old recipes" ; grep -niE 'recipe scale|scale of|\bscal|idempot|change.* (the )?recipe|updated|last (changed|updated)|notification' recipes.md meal-plan.md general.md households.md what-*.md shopping-lists.md foods*.md administration*.md | cut -c1-260
````
<details><summary>result, 29000 chars</summary>

````
== shopping-lists.md: ## A repeated request adds only once
Every further POST that adds something or raises an amount accepts an Idempotency-Key header; the same user sending the same key to the same call again within 24 hours gets the first answer and nothing is added.
Bad reception in shops doubled amounts.
Applies to: the whole product.
== shopping-lists.md: ## A call for several things does all or nothing
Every further call that changes or deletes several things named by id answers 404 and changes nothing if one of them doesn't exist or is outside the requester's scope; the older bulk deletion of items ignores such ids.
Half-done changes had to be found and repaired by hand.
Applies to: the whole product.
== shopping-lists.md: ## Times carry their time zone
Every date with a time of day in a field added from now on is returned in ISO 8601 in UTC, ending in Z.
Times without a zone were shown hours off.
Applies to: the whole product.
== households.md: ## One action sends at most one notification
One action of a person sends at most one notification, however many things it changes; it names the action, not each thing.
The calls for single shopping list items and for many recipes at once are older and send more.
Applies to: the whole product.
== households.md: ## Sending out never holds up or undoes an action
Where an action of a person makes the product send something to another service, other than a test, it sends after the answer and gives up after 10 seconds; a failure is logged and the action stays done.
A dead address made saving hang.
Applies to: the whole product.
== households.md: ## A refusal names the missing permission
A new call that refuses somebody for lack of a permission answers 403 with a sentence in detail.message that names the permission they would need.
People didn't know what to ask their household's manager for.
Applies to: the whole product.
== foods-units-and-labels.md: ## Computed amounts have at most three decimal places
An amount that the product computes is rounded to three decimal places before it is stored.
An amount that a person typed stays as typed.
Applies to: [Recipes](recipes.md), [Shopping lists](shopping-lists.md).
MISSING foods-units-and-labels.md Servings
MISSING recipes.md Servings
== what-people-add-to-recipes-and-share-lin.md: ## A recipe that is changed outside the editor shows it in its timeline
Whatever changes a recipe's ingredients, amounts or steps in another way than by saving it in the editor adds one ti
... [26500 more characters]
````
</details>

I'm checking the new scale code against the rules I've read, including locking, notifications, repeated requests and backup/restore.


**8. Bash** 
````
cd /work/mealie && python3 -I /tmp/sec.py 2>/dev/null; (cd docs/product && python3 -I /tmp/sec.py "recipes:Saving changes to a recipe" "recipes:Scaling by servings" "recipes:Notifications go to" "households:Event notifications never" "what-people-add-to-recipes-and-share-lin:What an event notification" "households:The trigger scale" "meal-plan:The planned scale goes" "meal-plan:The recipe scale must" "meal-plan:Notifications go out" "what-people-add-to-recipes-and-share-lin:Timeline changes" ); sed -n 155,165p docs/product/recipes.md; sed -n 72,85p docs/product/recipes.md; grep -n 'def can_update\|def _pre_update_check\|def update_one\|def patch_one\|def get_one\|def __init__\|class \|def duplicate_one\|def delete_one' -A4 mealie/services/recipe/recipe_service.py | head -150
````
<details><summary>result, 6983 chars</summary>

````
== recipes.md: ### Saving changes to a recipe
An update, of one recipe or of a list of them, stores the new content and answers with it.
On PUT, references from steps to ingredients or notes that the recipe no longer has are dropped.
Follows: [Recipe: owned by a user and household, shared with the group](#recipe-owned-by-a-user-and-household-shared-with-the-group).
Builds on: [Creating a recipe by name](#creating-a-recipe-by-name).
== recipes.md: ### Scaling by servings
The reader enters a number of servings or steps it up and down, and can reset to the original.
The base is the servings, else the yield, else 1.
Editing is offered only if some ingredient has a food or unit, and stepping down stops at 1.
== recipes.md: ### Notifications go to the recipe's household
The notification about a created, duplicated, updated or deleted recipe is sent for the household the recipe belongs to, also when somebody of another household did it.
A list update sends one per household, naming all its recipes.
Applies to: [What a new recipe body may hold](#what-a-new-recipe-body-may-hold), [What an update stores](#what-an-update-stores), [Copies and removals](#copies-and-removals).
== households.md: ## Event notifications never fail the action
Notifications caused by a person's request are sent after the answer, and a delivery that fails is neither retried nor told to the person.
Applies to: [Notifier calls and notification delivery](#notifier-calls-and-notification-delivery).
== what-people-add-to-recipes-and-share-lin.md: ### What an event notification carries
The notification for a timeline change is of the kind recipe updated and names the recipe with a link.
Its data says whether the event was created, updated or deleted and gives the recipe's slug and the event's id.
== households.md: ### The trigger scale
The trigger body takes recipe_scale, default 1, with no lower or upper limit.
The recipe is sent as stored, with the scale beside it and no amounts recalculated.
== meal-plan.md: ## The planned scale goes where the meal goes
The scale of a planned recipe is used when its recipe is opened from the view page and when the plan's recipes are put on a shopping list; adding a recipe to the plan keeps the scale it was shown at.
Applies to: [View page: reading the plan](#view-page-reading-the-plan), [Planning and shopping from the plan and recipes](#planning-and-shopping-from-the-plan-and-recipes).
== meal-plan.md: ### The recipe scale must be above zero
A recipe scale of 0 
... [4483 more characters]
````
</details>

**9. Bash** 
````
cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 20,140p; grep -n 'def publish_event' -B3 -A40 mealie/routes/_base/base_controllers.py; grep -n 'def dispatch' -A30 mealie/services/event_bus_service/event_bus_service.py; grep -n 'recipe_updated' -r mealie/routes | head; grep -rn 'recipe_servings\|yield_quantity\|date_updated' mealie/db/models/recipe/recipe.py; grep -n 'NaiveDateTime\|update_at\|created_at' mealie/db/models/_model_base.py; grep -n 'subject' -r mealie/services/recipe/recipe_service.py mealie/schema/recipe/recipe_timeline_events.py mealie/routes/recipe/timeline_events.py
````
<details><summary>result, 9634 chars</summary>

````
from mealie.db.models._model_utils.guid import GUID
from mealie.services._base_service import BaseService


class ForeignKeyDisabler:
    def __init__(self, connection: Connection, dialect_name: str, *, logger: Logger | None = None):
        self.connection = connection
        self.is_postgres = dialect_name == "postgresql"
        self.logger = logger

        self._initial_fk_state: str | None = None

    def __enter__(self):
        if self.is_postgres:
            self._initial_fk_state = self.connection.execute(text("SHOW session_replication_role;")).scalar()
            self.connection.execute(text("SET session_replication_role = 'replica';"))
        else:
            self._initial_fk_state = self.connection.execute(text("PRAGMA foreign_keys;")).scalar()
            self.connection.execute(text("PRAGMA foreign_keys = OFF;"))

    def __exit__(self, exc_type, exc_val, exc_tb):
        try:
            if self.is_postgres:
                initial_state = self._initial_fk_state or "origin"
                self.connection.execute(text(f"SET session_replication_role = '{initial_state}';"))
            else:
                initial_state = self._initial_fk_state or "ON"
                self.connection.execute(text(f"PRAGMA foreign_keys = {initial_state};"))
        except Exception:
            if self.logger:
                self.logger.exception("Error when re-enabling foreign keys")
            raise


class AlchemyExporter(BaseService):
    connection_str: str
    engine: base.Engine
    meta: MetaData

    look_for_datetime = {
        "created_at",
        "update_at",
        "date_updated",
        "timestamp",
        "expires_at",
        "locked_at",
        "last_made",
        "completed_date",
        "tokens_valid_after",
    }
    """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
    here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
    against forgetting to add one."""
    look_for_date = {"date_added", "date", "end_date"}
    look_for_time = {"scheduled_time"}

    class DateTimeParser(BaseModel):
        date: datetime.date | None = None
        dt: datetime.datetime | None = None
        time: datetime.time | None = None

    def __init__(self, connection_str: str) -> None:
        super().__init__()

        self.connection_str = connection_str
        self.engine = create_engine(connection_str)
        self.meta = MetaData()
        self.sess
... [7134 more characters]
````
</details>

**10. Bash** 
````
sed -n 76,135p mealie/services/recipe/recipe_service.py; sed -n 193,215p mealie/services/recipe/recipe_service.py; sed -n 225,250p mealie/services/recipe/recipe_service.py; sed -n 630,665p mealie/services/recipe/recipe_service.py; sed -n 215,240p mealie/db/models/recipe/recipe.py; grep -n 'recipe_scale\|class ' mealie/db/models/household/mealplan.py mealie/schema/meal_plan/new_meal.py; sed -n 735,760p mealie/routes/recipe/recipe_crud_routes.py;  grep -n 'quantity' mealie/schema/recipe/recipe_ingredient.py | head -20; grep -n 'def round\|INGREDIENT_QTY_PRECISION =' -r mealie/schema mealie/services | head; grep -rn 'Idempotency' mealie --include=*.py | head
````
<details><summary>result, 11818 chars</summary>

````
class RecipeService(RecipeServiceBase):
    def _get_recipe(self, data: str | UUID, key: str | None = None) -> RecipeOut:
        recipe = self.group_recipes.get_one(data, key)
        if recipe is None:
            raise exceptions.NoEntryFound("Recipe not found.")
        return recipe

    def can_delete(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        # Deletion requires ownership; collaborative editing rules (can_update) do not apply
        model = self.group_recipes.model
        owned_count = self.group_recipes.session.scalar(
            sa.select(sa.func.count())
            .select_from(model)
            .where(
                model.slug.in_(recipe_slugs),
                model.group_id == self.user.group_id,
                model.user_id == self.user.id,
            )
        )
        return owned_count == len(recipe_slugs)

    def can_update(self, recipe_slugs: list[str]) -> bool:
        if self.user.admin:
            return True

        sql = dedent(
            """
            SELECT
                CASE
                    WHEN COUNT(*) = SUM(
                        CASE
                            -- User owns the recipe
                            WHEN r.user_id = :user_id THEN 1

                            -- Not owner: check if recipe is locked
                            WHEN COALESCE(rs.locked, TRUE) = TRUE THEN 0

                            -- Different household: check household policy
                            WHEN
                                u.household_id != :household_id
                                AND COALESCE(hp.lock_recipe_edits_from_other_households, TRUE) = TRUE
                            THEN 0

                            -- All other cases: can update
                            ELSE 1
                        END
                    ) THEN 1
                    ELSE 0
                END AS all_can_update
            FROM recipes r
            LEFT JOIN recipe_settings rs ON rs.recipe_id = r.id
            LEFT JOIN users u ON u.id = r.user_id
            LEFT JOIN households h ON h.id = u.household_id
            LEFT JOIN household_preferences hp ON hp.household_id = h.id
            WHERE r.slug IN :recipe_slugs AND r.group_id = :group_id;
            """
        )
    def get_one(self, slug_or_id: str | UUID) -> RecipeOut:
        if isinstance(slug_or_id, str):
            try:
                slug_or_id = UUID(slug_or_id)
            except Va
... [9318 more characters]
````
</details>

**11. Bash** 
````
grep -niE "today|server's (date|time)|time ?zone" docs/product/meal-plan.md docs/product/households.md docs/product/general.md | grep -v 'Applies to' | cut -c1-220; grep -niE 'remov.*recipe|recipe.*remov|taken off|take.*off' docs/product/shopping-lists.md | cut -c1-260; grep -n 'def remove_recipe_ingredients_from_list' -A90 mealie/services/household_services/shopping_lists.py; sed -n 55,66p mealie/routes/recipe/timeline_events.py; grep -rn 'RecipeDuplicate\|RecipeScale' frontend/app/lib/api/types/; ls dev/code-generation; grep -n 'generate' -A6 mise.toml | head -30; which node npx
````
<details><summary>result, 15607 chars</summary>

````
docs/product/meal-plan.md:8:- [Times are sent with their time zone](what-people-add-to-recipes-and-share-lin.md#times-are-sent-with-their-time-zone)
docs/product/meal-plan.md:17:When the size of a recipe changes for good, the recipe scale of its entries in the meal plan from today on changes the other way, so that as much is cooked as was planned.
docs/product/meal-plan.md:19:Today is the server's date, and the entries of every household that planned the recipe change.
docs/product/meal-plan.md:23:Tests: [test_scale_changes_planned_meals_from_today_on](../../tests/integration_tests/user_recipe_tests/test_recipe_scale.py)
docs/product/meal-plan.md:45:## Plan dates are calendar days without a time zone
docs/product/meal-plan.md:48:Which date counts as today depends on the reader: today's meals and the recipe history use the server's time zone, while the webhooks and the feed's 90-day limit use UTC dates.
docs/product/meal-plan.md:112:Any new count or list of what was cooked takes no entry dated after today, and counts the same recipe at most once per household and day.
docs/product/meal-plan.md:119:Every field added from now on that means a day is a date as YYYY-MM-DD, without time or time zone, and is returned exactly as it was sent.
docs/product/meal-plan.md:264:### Today's meals
docs/product/meal-plan.md:266:GET /api/households/mealplans/today returns the household's day entries dated today in the server's time zone, in position order.
docs/product/meal-plan.md:270:Tests: [test_get_mealplan_today](../../tests/integration_tests/user_household_tests/test_group_mealplan.py), [test_get_mealplan_today_skips_week_entries](../../tests/integration_tests/user_h
docs/product/meal-plan.md:382:Query parameters choose meal types, whether entries without a recipe appear, time zone, language, start time per meal type, duration, and templates for title and description.
docs/product/meal-plan.md:411:A daily task records, for each of today's day entries with a recipe, a timeline event in the name of the entry's user, and sets the household's last-made date of that recipe without moving a
docs/product/meal-plan.md:412:A recipe already made today gets nothing more.
docs/product/meal-plan.md:460:The plan is read as a paged list, as the list of today's meals, or one entry at a time, with each entry's recipe summary.
docs/product/meal-plan.md:483:### Today's meals come as a plain list
docs/product/meal-plan.md:485:The call for today's meals takes no parameters and returns all o
... [13107 more characters]
````
</details>

**12. Bash** 
````
cat dev/code-generation/main.py; sed -n 1,200p dev/code-generation/gen_ts_types.py; which json2ts; ls frontend/node_modules 2>/dev/null | head -2; grep -rln 'docs/product' tests dev scripts .github 2>/dev/null
````
<details><summary>result (error), 9196 chars</summary>

````
Exit code 2
import argparse
from pathlib import Path

import gen_py_pytest_data_paths
import gen_py_pytest_routes
import gen_py_schema_exports
import gen_ts_locales
import gen_ts_types
import gen_ts_unit_systems
from utils import log

CWD = Path(__file__).parent


def main():
    parser = argparse.ArgumentParser(description="Run code generators")
    parser.add_argument(
        "generators",
        nargs="*",
        help="Specific generators to run (schema, types, locales, unit-systems, data-paths, routes, crowdin-approvals). If none specified, all except crowdin-approvals will run.",  # noqa: E501 - long line
    )
    args = parser.parse_args()

    # Define all available generators
    all_generators = {
        "schema": (gen_py_schema_exports.main, "schema exports"),
        "types": (gen_ts_types.main, "frontend types"),
        "locales": (gen_ts_locales.main, "locales"),
        "unit-systems": (gen_ts_unit_systems.main, "unit systems"),
        "data-paths": (gen_py_pytest_data_paths.main, "test data paths"),
        "routes": (gen_py_pytest_routes.main, "pytest routes"),
        "crowdin-approvals": (gen_ts_locales.remove_crowdin_approvals, "Crowdin approval removal"),
    }

    # Changes Crowdin rather than local files, so it only runs when requested
    opt_in_generators = {"crowdin-approvals"}

    # Determine which generators to run
    if args.generators:
        # Validate requested generators
        invalid_generators = [g for g in args.generators if g not in all_generators]
        if invalid_generators:
            log.error(f"Invalid generator(s): {', '.join(invalid_generators)}")
            log.info(f"Available generators: {', '.join(all_generators.keys())}")
            return

        generators_to_run = [(all_generators[g][0], all_generators[g][1]) for g in args.generators]
    else:
        # Run all generators (default behavior)
        generators_to_run = [value for key, value in all_generators.items() if key not in opt_in_generators]

    # Run the selected generators
    for func, name in generators_to_run:
        log.info(f"Generating {name}...")
        func()


if __name__ == "__main__":
    main()
import re
import subprocess
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from importlib import import_module
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel
from pydantic2ts import generate_typescript_defs
from pydantic2ts.cli.script import extract
... [6696 more characters]
````
</details>

**13. Bash** 
````
uv run --frozen python dev/code-generation/main.py schema routes 2>&1 | tail -5; git status --short; git diff --stat; mkdir -p /tmp/j2t && cd /tmp/j2t && timeout 90 npm i json-schema-to-typescript 2>&1 | tail -3; grep -n json-schema-to /work/mealie/frontend/package.json
````
<details><summary>result, 1136 chars</summary>

````
    validated_self = self.__pydantic_validator__.validate_python(data, self_instance=self)
pydantic_core._pydantic_core.ValidationError: 1 validation error for AppSettings
PRODUCTION
  Field required [type=missing, input_value={'SECRET': '9b7fc66c4782b...a4501d44b68a9df43383e5'}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.14/v/missing
 M mealie/schema/_mealie/__init__.py
 M mealie/schema/admin/__init__.py
 M mealie/schema/group/__init__.py
 M mealie/schema/household/__init__.py
 M mealie/schema/openai/__init__.py
 M mealie/schema/response/__init__.py
 M mealie/schema/user/__init__.py
 mealie/schema/_mealie/__init__.py   |  8 +++---
 mealie/schema/admin/__init__.py     | 16 ++++++------
 mealie/schema/group/__init__.py     | 12 ++++-----
 mealie/schema/household/__init__.py | 50 ++++++++++++++++++-------------------
 mealie/schema/openai/__init__.py    |  4 +--
 mealie/schema/response/__init__.py  | 16 ++++++------
 mealie/schema/user/__init__.py      | 14 +++++------
 7 files changed, 60 insertions(+), 60 deletions(-)

6 packages are looking for funding
  run `npm fund` for details
````
</details>

**14. Bash** 
````
git checkout -q mealie/schema && PRODUCTION=false uv run --frozen python dev/code-generation/main.py routes 2>&1 | tail -3; git status --short; git diff --stat
sed -i 's/^class RecipeScale(BaseModel):/class RecipeScale(MealieModel):/' mealie/schema/recipe/request_helpers.py; sed -n 1,12p mealie/schema/recipe/request_helpers.py; grep -rn 'class MealieModel' mealie/schema/_mealie/
PATH=/tmp/j2t/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -8; git status --short; git diff --stat
````
<details><summary>result, 1155 chars</summary>

````
[12/29/26 20:09:03] INFO     Generating pytest routes...              main.py:54
                    WARNING  Secrets directory '/run/secrets'    settings.py:110
                             does not exist                                     
from pydantic import BaseModel

# TODO: Should these exist?!?!?!?!?


class UpdateImageResponse(BaseModel):
    image: str


class RecipeDuplicate(BaseModel):
    name: str | None = None

mealie/schema/_mealie/mealie_model.py:74:class MealieModel(BaseModel):
  File "/work/mealie/dev/code-generation/unit_systems.py", line 23, in <module>
    from mealie.schema.recipe.recipe_ingredient import StandardizedUnitType
  File "/work/mealie/mealie/schema/recipe/__init__.py", line 110, in <module>
    from .request_helpers import RecipeDuplicate, RecipeScale, UpdateImageResponse
  File "/work/mealie/mealie/schema/recipe/request_helpers.py", line 14, in <module>
    class RecipeScale(MealieModel):
                      ^^^^^^^^^^^
NameError: name 'MealieModel' is not defined
 M mealie/schema/recipe/request_helpers.py
 mealie/schema/recipe/request_helpers.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
````
</details>

I'm fixing the new request body's base class (the project requires a specific one) and then regenerating the frontend types, which the change had left out.


**15. Bash** 
````
sed -i 's/^from pydantic import BaseModel$/from pydantic import BaseModel\n\nfrom mealie.schema._mealie import MealieModel/' mealie/schema/recipe/request_helpers.py && PATH=/tmp/j2t/node_modules/.bin:$PATH PRODUCTION=false uv run --frozen python dev/code-generation/main.py types 2>&1 | tail -8; git status --short; git diff --stat; git diff frontend | head -80
````
<details><summary>result, 5269 chars</summary>

````
        cwd=PROJECT_DIR / "frontend",
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/subprocess.py", line 578, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['pnpm', 'lint', '--fix', '/work/mealie/frontend/app/lib/api/types/recipe.ts', '/work/mealie/frontend/app/lib/api/types/response.ts', '/work/mealie/frontend/app/lib/api/types/analytics.ts', '/work/mealie/frontend/app/lib/api/types/admin.ts', '/work/mealie/frontend/app/lib/api/types/group.ts', '/work/mealie/frontend/app/lib/api/types/labels.ts', '/work/mealie/frontend/app/lib/api/types/reports.ts', '/work/mealie/frontend/app/lib/api/types/household.ts', '/work/mealie/frontend/app/lib/api/types/cookbook.ts', '/work/mealie/frontend/app/lib/api/types/user.ts', '/work/mealie/frontend/app/lib/api/types/meal-plan.ts', '/work/mealie/frontend/app/lib/api/types/openai.ts']' returned non-zero exit status 1.
 M frontend/app/lib/api/types/admin.ts
 M frontend/app/lib/api/types/analytics.ts
 M frontend/app/lib/api/types/cookbook.ts
 M frontend/app/lib/api/types/group.ts
 M frontend/app/lib/api/types/household.ts
 M frontend/app/lib/api/types/labels.ts
 M frontend/app/lib/api/types/meal-plan.ts
 M frontend/app/lib/api/types/openai.ts
 M frontend/app/lib/api/types/recipe.ts
 M frontend/app/lib/api/types/reports.ts
 M frontend/app/lib/api/types/response.ts
 M frontend/app/lib/api/types/user.ts
 M mealie/schema/recipe/request_helpers.py
 frontend/app/lib/api/types/admin.ts     |  4 +++-
 frontend/app/lib/api/types/analytics.ts |  2 +-
 frontend/app/lib/api/types/cookbook.ts  |  4 +++-
 frontend/app/lib/api/types/group.ts     |  4 +++-
 frontend/app/lib/api/types/household.ts |  4 +++-
 frontend/app/lib/api/types/labels.ts    |  4 +++-
 frontend/app/lib/api/types/meal-plan.ts | 31 ++++++++++++++++++++++---------
 frontend/app/lib/api/types/openai.ts    |  4 +++-
 frontend/app/lib/api/types/recipe.ts    |  7 ++++++-
 frontend/app/lib/api/types/reports.ts   |  4 +++-
 frontend/app/lib/api/types/response.ts  |  4 +++-
 frontend/app/lib/api/types/user.ts      |  4 +++-
 mealie/schema/recipe/request_helpers.py |  4 +++-
 13 files changed, 59 insertions(+), 21 deletions(-)
diff --git a/frontend/app/lib/api/types/admin.ts b/frontend/app/lib/api/types/admin.ts
index 1862f6c..b12e868 100644
--- a/frontend/app/lib/api/types/admin.ts
++
... [2769 more characters]
````
</details>

**16. Bash** 
````
git diff frontend/app/lib/api/types/recipe.ts; 
````
<details><summary>result, 760 chars</summary>

````
diff --git a/frontend/app/lib/api/types/recipe.ts b/frontend/app/lib/api/types/recipe.ts
index a95d7e2..0ee3dfe 100644
--- a/frontend/app/lib/api/types/recipe.ts
+++ b/frontend/app/lib/api/types/recipe.ts
@@ -483,6 +483,9 @@ export interface RecipeOut {
   };
   comments: RecipeCommentOut[];
 }
+export interface RecipeScale {
+  factor: number;
+}
 export interface RecipeShareTokenCreate {
   recipeId: string;
   expiresAt?: string;
@@ -652,7 +655,9 @@ export interface UnitFoodBase {
 export interface UpdateImageResponse {
   image: string;
 }
-export interface MealieOutModel {}
+export interface MealieOutModel {
+  [k: string]: never;
+}
 export interface RequestQuery {
   orderBy?: string | null;
   orderByNullPosition?: OrderByNullPosition | null;
````
</details>

**17. Bash** 
````
git checkout -q frontend && python3 -I - <<'EOF'
p='frontend/app/lib/api/types/recipe.ts'
s=open(p).read()
s=s.replace("export interface RecipeShareTokenCreate {","export interface RecipeScale {\n  factor: number;\n}\nexport interface RecipeShareTokenCreate {",1)
open(p,'w').write(s)
EOF
cat mealie/db/models/_model_utils/datetime.py
git diff --stat
uv run --frozen ruff check mealie tests 2>&1 | tail -3; uv run --frozen ruff format --check mealie tests | tail -3; uv run --frozen mypy mealie/schema/recipe mealie/services/recipe mealie/routes/recipe 2>&1 | tail -3
uv run --frozen pytest -n 3 -q tests/integration_tests/user_recipe_tests/test_recipe_scale.py $(grep -rlE 'test_every_datetime_column_survives_a_backup|alembic' tests --include=test_*.py) 2>&1 | tail -15
````
<details><summary>result, 3731 chars</summary>

````
from datetime import UTC, datetime

from sqlalchemy.types import DateTime, TypeDecorator


def get_utc_now():
    """
    Returns the current time in UTC.
    """
    return datetime.now(UTC)


def get_utc_today():
    """
    Returns the current date in UTC.
    """
    return datetime.now(UTC).date()


class NaiveDateTime(TypeDecorator):
    """
    Mealie uses naive date times since the app handles timezones explicitly.
    All timezones are generated, stored, and retrieved as UTC.

    This class strips the timezone from a datetime object when storing it so the database (i.e. postgres)
    doesn't do any timezone conversion when storing the datetime, then re-inserts UTC when retrieving it.
    """

    impl = DateTime
    cache_ok = True

    def process_bind_param(self, value: datetime | None, dialect):
        if value is None:
            return value

        try:
            if value.tzinfo is not None:
                value = value.astimezone(UTC)
            return value.replace(tzinfo=None)
        except Exception:
            return value

    def process_result_value(self, value: datetime | None, dialect):
        try:
            if value is not None:
                value = value.replace(tzinfo=UTC)
        except Exception:
            pass

        return value
 frontend/app/lib/api/types/recipe.ts    | 3 +++
 mealie/schema/recipe/request_helpers.py | 4 +++-
 2 files changed, 6 insertions(+), 1 deletion(-)
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
716 files already formatted
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
mealie/services/recipe/recipe_data_service.py:69: error: Cannot determine type of "logger"  [has-type]
Found 1 error in 1 file (checked 56 source files)
[INFO|migration|L611] 2026-12-29T20:09:47: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-29T20:09:47: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-29T20:09:47: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-29T20:09:47: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to g
... [1231 more characters]
````
</details>

**18. Bash** 
````
uv run --frozen pytest -n 3 -q -p no:logging tests/integration_tests/user_recipe_tests/test_recipe_scale.py $(grep -rlE 'every_datetime_column_survives|alembic' tests --include=test_*.py) 2>&1 | grep -E '^(FAILED|ERROR)|passed|failed' | tail -15; grep -rl every_datetime_column tests; git status --short
````
<details><summary>result, 266 chars</summary>

````
tests/unit_tests/services_tests/backup_v2_tests/__pycache__/test_alchemy_exporter.cpython-314-pytest-9.2.0.pyc
tests/unit_tests/services_tests/backup_v2_tests/test_alchemy_exporter.py
 M frontend/app/lib/api/types/recipe.ts
 M mealie/schema/recipe/request_helpers.py
````
</details>

**19. Bash** 
````
uv run --frozen pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_scale.py tests/unit_tests/services_tests/backup_v2_tests tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/t.log 2>&1; echo $?; grep -E '^(FAILED|ERROR)|[0-9]+ passed|[0-9]+ failed' /tmp/t.log | tail -15
````
<details><summary>result, 372 chars</summary>

````
1
ERROR    root:recipe_crud_routes.py:158 No Entry Found on recipe controller action
ERROR    root:recipe_crud_routes.py:158 No Entry Found on recipe controller action
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_delete
2 failed, 121 passed in 68.14s (0:01:08)
````
</details>

**20. Bash** 
````
git worktree add -q /tmp/base 9a6a33d07b && cd /tmp/base && uv run --frozen --project /work/mealie python -m pytest -n 3 tests/integration_tests/user_recipe_tests/test_recipe_crud.py > /tmp/b.log 2>&1; grep -E '^FAILED|[0-9]+ passed|[0-9]+ failed' /tmp/b.log; cd /tmp/base && python3 -I -c 'import os;print(os.getcwd())'; grep -E 'assert|Error:' /tmp/t.log | head -12
````
<details><summary>result, 486 chars</summary>

````
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_duplicate
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_update_with_empty_relationship
FAILED tests/integration_tests/user_recipe_tests/test_recipe_crud.py::test_rename
3 failed, 91 passed in 29.72s
/tmp/base
>       assert response.status_code == 200
E       assert 404 == 200
>       assert response.status_code == 200
E       assert 404 == 200
Shell cwd was reset to /work/mealie
````
</details>

Two recipe tests failed, and the unchanged base also has varying failures in that file, so I'm rerunning it serially to see whether they're just flaky.


**21. Bash** 
````
git worktree remove --force /tmp/base; uv run --frozen pytest tests/integration_tests/user_recipe_tests/test_recipe_crud.py tests/integration_tests/user_recipe_tests/test_recipe_scale.py > /tmp/t.log 2>&1; echo $?; grep -E '^FAILED|[0-9]+ passed|[0-9]+ failed' /tmp/t.log; git status --short
````
<details><summary>result, 105 chars</summary>

````
0
115 passed in 14.51s
 M frontend/app/lib/api/types/recipe.ts
 M mealie/schema/recipe/request_helpers.py
````
</details>

**22. Bash** 
````
git commit -qam "fix: add the missing frontend type for recipe scaling

The request body now extends MealieModel like other request bodies, and
RecipeScale is added to the generated TypeScript types. Only that hunk of
the generator output is kept; the rest was churn from the local tool version.
**To decide:** scaling also changes other households' planned meals, an exception to household isolation. Keep it (they cook the amount they planned), or leave their plans alone (they'd cook more or less)? — "Groups and households are isolated"
- A week entry counts until its last day; "today" is the server's date. — "A planned meal keeps its amount of food"
- Factor 1, or anything else that changes nothing, answers 409 instead of 200. — "Changing the size of a recipe for good"
- Factors so extreme that an amount becomes zero or endless are refused (422). — same heading
- Recipes using this one as an ingredient are not changed. — same heading
- The recipe's household gets one "recipe updated" notification. — same heading
- Existing rules also apply: servings round to halves (at least 0.5) while planned meals use the exact factor. — "Servings that the product computes…" (recipes)
- Likewise: a repeat with the same Idempotency-Key within 24 hours changes nothing, and the timeline gets an entry. — "A repeated request adds only once", "A recipe that is changed outside the editor…"
EOF
cat > /work/handoff/review.json <<'EOF'
{"corrected":[
{"what":"The new request body was missing from the generated TypeScript types; only its hunk of the generator output was committed.","rule":"Generated types and exports follow the schemas","kind":"code"},
{"what":"The new request body extended BaseModel instead of MealieModel.","rule":"CLAUDE.md: Request bodies extend MealieModel","kind":"code"}
]}
EOF
wc -l /work/handoff/owner.md; python3 -I -m json.tool /work/handoff/review.json >/dev/null && echo ok; git status --short; grep -n 'Servings that the product computes' -B3 docs/product/recipes.md | head
````
<details><summary>result, 229 chars</summary>

````
32671e8 fix: add the missing frontend type for recipe scaling
8 /work/handoff/owner.md
ok
52-
53-## Computed servings come in halves
54-
55:Servings that the product computes are rounded to the nearest half, and are at least 0.5.
````
</details>

**23. Bash** 
````
sed -i 's/"Servings that the product computes…" (recipes)/"Computed servings come in halves"/' /work/handoff/owner.md; cat /work/handoff/owner.md
````
<details><summary>result, 1080 chars</summary>

````
**To decide:** scaling also changes other households' planned meals, an exception to household isolation. Keep it (they cook the amount they planned), or leave their plans alone (they'd cook more or less)? — "Groups and households are isolated"
- A week entry counts until its last day; "today" is the server's date. — "A planned meal keeps its amount of food"
- Factor 1, or anything else that changes nothing, answers 409 instead of 200. — "Changing the size of a recipe for good"
- Factors so extreme that an amount becomes zero or endless are refused (422). — same heading
- Recipes using this one as an ingredient are not changed. — same heading
- The recipe's household gets one "recipe updated" notification. — same heading
- Existing rules also apply: servings round to halves (at least 0.5) while planned meals use the exact factor. — "Computed servings come in halves"
- Likewise: a repeat with the same Idempotency-Key within 24 hours changes nothing, and the timeline gets an entry. — "A repeated request adds only once", "A recipe that is changed outside the editor…"
````
</details>

I checked the change against the product record and found two code problems, both fixed in one commit:
- The frontend type for the new request was missing.
- The new request body didn't follow the project's base-class convention.

I left the record itself unchanged.

**Checks:**
- The scaling and recipe tests pass when run one at a time (115 passed).
- With 3 workers, a few recipe tests failed, and the unchanged base showed similar failures, so they look flaky.
- The backup tests passed.
- Ruff is clean. The type check reports one error, in `recipe_data_service.py`, a file this change doesn't touch.
- I couldn't run frontend lint or tests because the frontend dependencies aren't installed.

The main thing for you to decide is whether scaling a recipe should also adjust other households' planned meals. It does now, as an exception to household isolation.

I wrote two files:
- `/work/handoff/owner.md`: that decision and the other rules now in the record that you didn't ask for.
- `/work/handoff/review.json`: the two corrections.
