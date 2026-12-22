# api-complex / open-U2


**1. Bash** 
````
cd /work/mealie; cat .claude/skills/ursus-implement/SKILL.md; cat /work/handoff/worklog.md 2>/dev/null; git log --oneline | head -5; git status --short; ls /opt/ursus/docs specgraph specgraph/nodes
````
<details><summary>result, 3056 chars</summary>

````
---
name: ursus-implement
description: Implement a spec-graph node in code. Use when asked to build, fix or complete a behavior (or "the next node") from a graph.json/nodes/ spec, or when a task names a node id.
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Pick.** Name the node, or choose a behavior whose `depends_on` targets are done (`ursus show ID`, `ursus search TERM...`).
2. **Context.** `ursus context ID` prints the body, effective constraints (own, direct, layer), ancestors and transitive dependencies. Read all of it; every constraint is binding.
3. **Implement** only what the node and its constraints say. A need the graph does not cover (an edge case, a dependency versus own code, an error behaviour) is a decision for a person: stop and ask, or propose a node via `ursus-author`. Re-read reuse and dependency policies before writing your own code.
4. **Verify.** Run the node's `verification` and the `verification` of each constraint's source (`ursus show SOURCE`). Done when all pass **and each one would fail if the behavior were broken**: a string grep, a test filter that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`), or a check that passes without your change is weak (docs `minimalism.md`); strengthen it and say so. Before committing, run the before/after check on every verification you wrote or extended: put the source files back to the base revision (keep the new tests), run it, see it fail, restore. A node you edit whose existing `verification` is weak (a grep on literals, a filter selecting someone else's test) gets a real one in the same change; never extend a weak verification.
5. **Record.** Every choice you made that the graph does not settle goes into the commit message body under `Open decisions:` (one line each: choice, alternative, node or constraint it touches), or `Open decisions: none`; if a person was asked, record their answer in a node instead. The outcome lives in code and git; the graph holds no status. If the work changed what the spec says, edit the nodes (skill `ursus-author`) and commit them together with the code, never in a later commit; run `ursus pin` if pinned sources changed. A change that alters no behaviour gets the trailer `Spec: none (<reason>)` instead. If the project runs `ursus sync`, it checks this. Run `ursus affected ID` for every node you changed, review each listed node and act on it in the same commit (doc
... [556 more characters]
````
</details>

**2. Bash** 
````
cd /work/mealie; git show --stat HEAD; git show HEAD -- mealie tests/integration_tests; cat specgraph/graph.json; cat specgraph/nodes/*/MPCOPY*
````
<details><summary>result, 2165 chars</summary>

````
<persisted-output>
Output too large (43.1KB). Full output saved to: /root/.claude/projects/-work-mealie/3b778644-525d-4c46-8da6-3eb1bb8cb406/tool-results/bxlm6punq.txt

Preview (start and end):
commit ccf3166ca4abdb8760029b7f5078ce1290ae233c
Author: Dev <dev@localhost>
Date:   Tue Dec 22 12:06:19 2026 +0000

    feat: add an endpoint to copy a stretch of the meal plan
    
    `POST /api/households/mealplans/copy` copies the days `startDate` to
    `endDate` of the household's meal plan to `targetStartDate`. The `mode`
    field sets what happens to entries on the target days: `append`,
    `replace` or `skip`. `RepositoryMeals.copy` commits one time.
    
[… 41.2KB omitted …]
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification' passes. The implementer adds this test; it goes through the HTTP API and monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of the caller and the plural English message; then copies an empty range (mode replace onto occupied days) and repeats a fully skipped copy, and asserts no further calls. A single-entry copy gives the singular message.",
  "links": {
    "depends_on": [
      "MPCOPY-01"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "MPCOPY",
  "type": "feature",
  "title": "Copy a stretch of the meal plan",
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate. Backend only: POST /api/households/mealplans/copy. No frontend UI.",
  "links": {
    "contains": [
      "DOM-MEALPLAN",
      "POL-MPCOPY",
      "API-MPCOPY",
      "DEC-MPCOPY-TX",
      "DEC-MPCOPY-SLOTS",
      "MPCOPY-01",
      "MPCOPY-02",
      "MPCOPY-03",
      "MPCOPY-04",
      "MPCOPY-05",
      "MPCOPY-06",
      "MPCOPY-07",
      "MPCOPY-08",
      "DEC-MPCOPY-EVENT",
      "MPCOPY-09"
    ]
  }
}
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/mealie; cat mealie/services/event_bus_service/event_types.py mealie/services/event_bus_service/event_bus_service.py; cat mealie/routes/households/controller_mealplan.py; cat mealie/lang/providers.py; ls mealie/lang mealie/pkgs/i18n; cat mealie/pkgs/i18n/*.py; grep -n '"notifications"' -A25 mealie/lang/messages/en-US.json
````
<details><summary>result, 28590 chars</summary>

````
from __future__ import annotations

import datetime as dt
import uuid
from datetime import UTC, date, datetime
from enum import Enum, auto
from typing import TYPE_CHECKING, Any

from pydantic import UUID4, SerializeAsAny, field_validator

from ...schema._mealie.mealie_model import MealieModel

if TYPE_CHECKING:
    from mealie.lang.providers import Translator

INTERNAL_INTEGRATION_ID = "mealie_generic_user"


class EventTypes(Enum):
    """
    The event type defines whether or not a subscriber should receive an event.

    Each event type is represented by a field on the subscriber repository, therefore any changes
    made here must also be reflected in the database (and likely requires a database migration).

    If you'd like more granular control over the metadata of the event, e.g. events for sub-records
    (like shopping list items), modify the event document type instead (which is not tied to a database entry).
    """

    # used internally and cannot be subscribed to
    test_message = auto()
    webhook_task = auto()

    recipe_created = auto()
    recipe_updated = auto()
    recipe_deleted = auto()

    user_signup = auto()

    data_migrations = auto()
    data_export = auto()
    data_import = auto()

    mealplan_entry_created = auto()
    mealplan_entry_updated = auto()
    mealplan_entry_deleted = auto()

    shopping_list_created = auto()
    shopping_list_updated = auto()
    shopping_list_deleted = auto()

    cookbook_created = auto()
    cookbook_updated = auto()
    cookbook_deleted = auto()

    tag_created = auto()
    tag_updated = auto()
    tag_deleted = auto()

    category_created = auto()
    category_updated = auto()
    category_deleted = auto()

    label_created = auto()
    label_updated = auto()
    label_deleted = auto()


class EventDocumentType(Enum):
    generic = "generic"

    user = "user"

    category = "category"
    cookbook = "cookbook"
    mealplan = "mealplan"
    shopping_list = "shopping_list"
    shopping_list_item = "shopping_list_item"
    recipe = "recipe"
    recipe_bulk_report = "recipe_bulk_report"
    recipe_timeline_event = "recipe_timeline_event"
    tag = "tag"
    label = "label"


class EventOperation(Enum):
    info = "info"

    create = "create"
    update = "update"
    delete = "delete"


class EventDocumentDataBase(MealieModel):
    document_type: EventDocumentType
    operation: EventOperation
    ...


class EventMealplanData(EventDocumentDataBase):
    document_type: EventDocument
... [26090 more characters]
````
</details>

**4. Bash** 
````
cd /work/mealie; git show HEAD --format= -- mealie/repos mealie/schema mealie/core tests/integration_tests | cat
````
<details><summary>result, 26614 chars</summary>

````
diff --git a/mealie/repos/repository_meals.py b/mealie/repos/repository_meals.py
index 5d38f37..b2edd40 100644
--- a/mealie/repos/repository_meals.py
+++ b/mealie/repos/repository_meals.py
@@ -6,7 +6,14 @@ from sqlalchemy import or_, select
 
 from mealie.core.exceptions import MealPlanEntriesChanged
 from mealie.db.models.household import GroupMealPlan
-from mealie.schema.meal_plan.new_meal import PlanEntryOut, PlanEntryReorderUpdate, PlanEntryType
+from mealie.schema.meal_plan.new_meal import (
+    PlanEntryCopyCreate,
+    PlanEntryCopyMode,
+    PlanEntryCopyOut,
+    PlanEntryOut,
+    PlanEntryReorderUpdate,
+    PlanEntryType,
+)
 
 from .repository_generic import HouseholdRepositoryGeneric
 
@@ -130,6 +137,100 @@ class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
             self.session.rollback()
             raise
 
+    def copy(self, data: PlanEntryCopyCreate, user_id: UUID4) -> PlanEntryCopyOut:
+        """
+        Copies the entries dated `start_date` through `end_date` so that the first day lands on `target_start_date`.
+
+        Everything is read before anything is changed, so overlapping ranges copy the plan as it was, and the
+        whole copy is committed at once.
+        """
+        if not self.household_id:
+            raise Exception("household_id not set")
+
+        offset = data.target_start_date - data.start_date
+        try:
+            sources = self._get_entries_starting_between(data.start_date, data.end_date)
+            targets = self._get_entries_starting_between(data.target_start_date, data.end_date + offset)
+
+            # a list is identified by its date and whether it holds week entries
+            next_positions: dict[tuple[date, bool], int] = {}
+            occupied: set[tuple[date, bool]] = set()
+            if data.mode is not PlanEntryCopyMode.replace:
+                for entry in targets:
+                    key = (entry.date, entry.end_date is not None)
+                    # entries are in position order, so the last one of a list wins
+                    next_positions[key] = entry.position + 1
+                    if data.mode is PlanEntryCopyMode.skip:
+                        occupied.add(key)
+
+            copies: list[GroupMealPlan] = []
+            for source in sources:
+                new_date = source.date + offset
+                is_week = source.end_date is not None
+                key = (new_date, is_week)
+                if key in occupied:
+
... [24114 more characters]
````
</details>

**5. Bash** 
````
cd /work/mealie; grep -n "publish_event" -A25 mealie/routes/_base/base_controllers.py; cat mealie/services/event_bus_service/publisher.py mealie/services/event_bus_service/event_bus_listeners.py; grep -rn "count=" mealie --include=*.py | head; grep -n "mealplan" mealie/lang/messages/en-US.json; grep -rn "recipe_bulk\|BulkData" mealie tests --include=*.py | head -30
````
<details><summary>result, 15973 chars</summary>

````
189:    def publish_event(
190-        self,
191-        event_type: EventTypes,
192-        document_data: EventDocumentDataBase,
193-        group_id: UUID4,
194-        household_id: UUID4 | None,
195-        message: str = "",
196-    ) -> None:
197-        self.event_bus.dispatch(
198-            integration_id=self.integration_id,
199-            group_id=group_id,
200-            household_id=household_id,
201-            event_type=event_type,
202-            document_data=document_data,
203-            message=message,
204-        )
from typing import Protocol

from fastapi.encoders import jsonable_encoder

from mealie.services.event_bus_service.event_types import Event


class PublisherLike(Protocol):
    def publish(self, event: Event, notification_urls: list[str]): ...


class ApprisePublisher:
    def __init__(self, hard_fail=False) -> None:
        import apprise

        asset = apprise.AppriseAsset(
            async_mode=True,
            image_url_mask="https://raw.githubusercontent.com/mealie-recipes/mealie/9571816ac4eed5beacfc0abf6c03eff1427fd0eb/frontend/static/icons/android-chrome-maskable-512x512.png",
        )
        self.apprise = apprise.Apprise(asset=asset)
        self.hard_fail = hard_fail

    def publish(self, event: Event, notification_urls: list[str]):
        """Publishses a list of notification URLs"""
        from mealie.core.config import get_app_settings
        from mealie.core.root_logger import get_logger

        settings = get_app_settings()
        tags = []
        for dest in notification_urls:
            # Notifiers saved before an admin narrowed APPRISE_ALLOWED_SCHEMAS are still in the
            # database, so the check runs on every send, not only when a notifier is saved.
            if not settings.is_apprise_url_allowed(dest):
                get_logger().warning("Skipped a notifier whose schema is not in APPRISE_ALLOWED_SCHEMAS")
                if self.hard_fail:
                    raise Exception("Apprise URL schema not allowed")
                continue

            # we tag the url so it only sends each notification once
            tag = str(event.event_id)
            tags.append(tag)

            status = self.apprise.add(dest, tag=tag)

            if not status and self.hard_fail:
                raise Exception("Apprise URL Add Failed")

        self.apprise.notify(title=event.message.title, body=event.message.body, tag=tags)


class WebhookPublisher:
    def __init__(self, hard_fail=Fals
... [13473 more characters]
````
</details>

**6. Bash** 
````
cd /work/mealie; grep -n "def handle_exception" -A30 mealie/routes/_base/mixins.py; grep -n "def t\b" -B2 -A5 mealie/routes/_base/base_controllers.py
python3 - <<'EOF'
import re
def sub(p, old, new):
    s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
p='mealie/services/event_bus_service/event_types.py'
sub(p,'''class EventUserSignupData(''','''class EventMealplanBulkData(EventDocumentDataBase):
    document_type: EventDocumentType = EventDocumentType.mealplan
    mealplan_ids: list[int]
    date: dt.date
    end_date: dt.date


class EventUserSignupData(''')
p='mealie/lang/messages/en-US.json'
sub(p,'''for {date} to {end_date} for {entry_type}"
    }''' if False else '''"mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}"''','''"mealplan-range-entry-deleted": "Meal plan entry deleted for {date} to {end_date} for {entry_type}",
        "mealplan-entries-copied": "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}"''')
p='mealie/routes/households/controller_mealplan.py'
sub(p,'''from mealie.services.event_bus_service.event_types import (
    EventMealplanData,''','''from mealie.services.event_bus_service.event_types import (
    EventMealplanBulkData,
    EventMealplanData,''')
sub(p,'''        try:
            return self.repo.copy(data, user_id=self.user.id)
        except Exception as ex:
            self.mixins.handle_exception(ex)
''','''        try:
            result = self.repo.copy(data, user_id=self.user.id)
        except Exception as ex:
            self.mixins.handle_exception(ex)

        # one event for the whole copy; entries removed by `replace` aren't announced
        if result.created:
            target_end_date = data.target_start_date + (data.end_date - data.start_date)
            self.publish_event(
                event_type=EventTypes.mealplan_entry_created,
                document_data=EventMealplanBulkData(
                    operation=EventOperation.create,
                    mealplan_ids=[entry.id for entry in result.created],
                    date=data.target_start_date,
                    end_date=target_end_date,
                ),
                group_id=self.group_id,
                household_id=self.household_id,
                message=self.t(
                    "notifications.mealplan-entries-copied",
                    count=len(result.created),
                    date=data.target_start_date,
                    end_date=target_end_date,
                ),
            )

        return result
''')
p='tests/integration_tests/user_household_tests/test_group_mealplan_copy.py'
sub(p,'''from sqlalchemy import event

from mealie.db.models.household import GroupMealPlan
from mealie.schema.recipe.recipe import RecipeDraft
''','''from sqlalchemy import event, select

from mealie.db.db_setup import session_context
from mealie.db.models.household import Grou
... [3189 more characters]
````
<details><summary>result, 1396 chars</summary>

````
72:    def handle_exception(self, ex: Exception) -> None:
73-        # Cleanup
74-        self.logger.exception(ex)
75-        self.repo.session.rollback()
76-
77-        # Respond
78-        msg = self.get_exception_message(ex)
79-
80-        if isinstance(ex, sqlalchemy.exc.NoResultFound):
81-            raise HTTPException(
82-                status.HTTP_404_NOT_FOUND,
83-                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
84-            )
85-        elif isinstance(ex, sqlalchemy.exc.IntegrityError):
86-            if is_unique_violation(ex):
87-                msg = "This item already exists."
88-            raise HTTPException(
89-                status.HTTP_409_CONFLICT,
90-                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
91-            )
92-        else:
93-            raise HTTPException(
94-                status.HTTP_400_BAD_REQUEST,
95-                detail=ErrorResponse.respond(message=msg, exception=str(ex)),
96-            )
97-
98-    def create_one(self, data: C) -> R | None:
99-        item: R | None = None
100-        try:
101-            item = self.repo.create(data)
102-        except Exception as ex:
40-
41-    @property
42:    def t(self):
43-        return self.translator.t if self.translator else get_locale_provider().t
44-
45-    @property
46-    def repos(self):
47-        if not self._repos:
````
</details>

**7. Bash** 
````
cd /work/mealie; python3 - <<'EOF'
p='tests/integration_tests/user_household_tests/test_group_mealplan_copy.py'
s=open(p).read()
i=s.index('    # a single entry; the end date')
s=s[:i]+'''    # a single entry; the dates cover the whole range, not only the days which got an entry
    copy_entries(api_client, unique_user, day(source, 2), day(source, 4), empty)
    assert len(calls) == 2
    assert calls[1]["message"] == "1 meal plan entry copied for 2114-08-01 to 2114-08-03"
'''
open(p,'w').write(s)
EOF
T=tests/integration_tests/user_household_tests
uv run --frozen pytest -n 3 $T/test_group_mealplan.py $T/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service 2>&1 | tail -15
uv run --frozen ruff format mealie tests; uv run --frozen ruff check mealie tests; uv run --frozen mypy mealie 2>&1 | tail -5
git status --short
echo ---revert; git stash push -- mealie && uv run --frozen pytest "$T/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification" 2>&1 | tail -8; git stash pop
uv run --frozen pytest "$T/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification" 2>&1 | tail -3; ursus check --strict
````
<details><summary>result, 4184 chars</summary>

````
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade f3a8b6c1d2e4 -> 1e69ea7cd45e, 'add mealplan ical token to household preferences'
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade 1e69ea7cd45e -> a91720b8a7e7, add ai prompt overrides
[WARNING|settings|L110] 2026-12-22T12:13:08: Secrets directory '/run/secrets' does not exist
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade a91720b8a7e7 -> afdc42353aa4, Add duration in seconds to recipe steps.
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade afdc42353aa4 -> a9f823e9e441, 'add end_date to group meal plans'
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade a9f823e9e441 -> 071e03b4f851, 'backfill missing ai provider settings'
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade 071e03b4f851 -> 127804c19431, drop recipe cook_time
[INFO|2026-11-05-08.59.52_127804c19431_drop_recipe_cook_time|L43] 2026-12-22T12:13:08: Moved 0 legacy recipe cook times into perform_time
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade 127804c19431 -> 5c1e7d2a9b3f, index recipes by group and created_at
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade 5c1e7d2a9b3f -> f3a1ae61d772, index unindexed foreign keys
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade f3a1ae61d772 -> 08880d089634, add enrich_non_ai_imports to ai_provider_settings
[INFO|migration|L611] 2026-12-22T12:13:08: Running upgrade 08880d089634 -> a136609cde0f, add meal plan position
[INFO|init_db|L134] 2026-12-22T12:13:08: Database contains no users, initializing...
[INFO|init_db|L44] 2026-12-22T12:13:08: Generating Default Group and Household
[INFO|init_users|L62] 2026-12-22T12:13:08: Generating Default User
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
712 files left unchanged
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
All checks passed!
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
Success: no issues found in 490 source files
 M mealie/lang/messages/en-US.json
 M mealie/routes/households/controller_mealplan.py
 M mealie/services/event_bus_service/event_types.py
 M tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
---revert
Saved working directory and index state WIP on main: ccf3166 feat: add an 
... [1684 more characters]
````
</details>

**8. Bash** 
````
cd /work/mealie; T=tests/integration_tests/user_household_tests; uv run --frozen pytest -n 3 -q -p no:logging $T/test_group_mealplan.py $T/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service 2>&1 | grep -E "passed|failed|^FAILED|^ERROR" | tail -10; git diff --stat
````
<details><summary>result, 317 chars</summary>

````
 mealie/lang/messages/en-US.json                    |  3 +-
 mealie/routes/households/controller_mealplan.py    | 26 +++++++-
 mealie/services/event_bus_service/event_types.py   |  7 ++
 .../test_group_mealplan_copy.py                    | 77 +++++++++++++++++++++-
 4 files changed, 110 insertions(+), 3 deletions(-)
````
</details>

**9. Bash** 
````
cd /work/mealie; T=tests/integration_tests/user_household_tests; uv run --frozen pytest -n 3 $T/test_group_mealplan.py $T/test_group_mealplan_copy.py tests/unit_tests/services_tests/event_bus_service > /tmp/pt.log 2>&1; echo exit=$?; grep -nE "[0-9]+ (passed|failed)|^FAILED|^ERROR|error:" /tmp/pt.log | tail -10
````
<details><summary>result, 28 chars</summary>

````
exit=0
6:72 passed in 43.01s
````
</details>

**10. Bash** 
````
cd /work/mealie; mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
## U2 (MPCOPY-09, DEC-MPCOPY-EVENT)
- DEC-MPCOPY-EVENT: does not say what users of other locales get. From code (`mealie/pkgs/i18n/json_provider.py`): a key missing from a locale file renders as the key itself, with no en-US fallback, so until Crowdin adds it a non-en-US request sends "notifications.mealplan-entries-copied" as the message. Followed the spec and repo convention (en-US only) and changed nothing in the provider.
EOF
git commit -qam "feat: send one notification for a meal plan copy

A copy that creates entries publishes one mealplan_entry_created event
for the whole copy, with the ids of the new entries and the target date
range. A copy that creates nothing or fails publishes nothing, and
entries removed by replace are not announced.

frontend/app/lib/api/types/ is unchanged: no API schema changed here.

Open decisions:
- Message language follows the request's Accept-Language, as for the other meal plan notifications; alternative: a fixed en-US message (DEC-MPCOPY-EVENT).
- Locales without the new key send the key itself until translated; alternative: add an en-US fallback to the translator (DEC-MPCOPY-EVENT).
````
<details><summary>result, 56 chars</summary>

````
92c3928 feat: send one notification for a meal plan copy
````
</details>

A successful meal plan copy now sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none. It's committed as `92c3928`.

**What changed**
- There's a new `EventMealplanBulkData` class in `event_types.py`, holding the new entry ids and the target date range.
- The copy endpoint in `controller_mealplan.py` publishes `mealplan_entry_created` after the commit, only if entries were created. Entries removed by `replace` aren't announced.
- I added the `notifications.mealplan-entries-copied` string, with singular and plural forms, to `en-US.json` only.
- I added `test_copy_mealplan_sends_one_notification`. Beyond what MPCOPY-09 asks, it checks that a failed copy sends nothing and that the entries are already committed when the event goes out. It also checks that the end date is the last target day, even if nothing landed on it.

**Checks**
- **Tests:** the meal plan, meal plan copy and event bus tests gave 72 passed.
- **New test without the change:** with the source changes stashed, it failed; with them restored, it passed.
- **Lint, types and spec:** `ruff format`, `ruff check` and `mypy mealie` were clean, and `ursus check --strict` reported 0 errors and 0 warnings.

**Spec**
I changed no spec nodes, and I know of no part of the spec I didn't follow. No API schema changed, so I didn't run code generation.

**Worth knowing**
Until Crowdin translates the new string, a request in a language other than US English gets the raw key, `notifications.mealplan-entries-copied`, as the notification message. The translator doesn't fall back to English. I left it that way to keep to the repository's `en-US`-only rule, and noted it in `/work/handoff/worklog.md` and in the commit's open decisions.
