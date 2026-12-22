# api-complex-change / quality-1


**1. Bash** 
````
cd /work/review; cat request.md; ls; ls start; wc -l *.patch
````
<details><summary>result, 1919 chars</summary>

````
# Meal plan copy: meal by meal, and undo

Copying the meal plan is in use, and two things keep coming up: `skip` and `replace` are too coarse, and people want to take a copy back.

**Meal by meal.** On a target day it is now the meal type that decides, not the whole day.

- `skip`: if the target day already has a dinner, the copied dinners for that day are left out, but a copied breakfast still goes in. The answer's `skippedDays` is replaced by `skipped`: a list of `{"date", "entryType"}` of the meals that were left out, by date. A meal that had nothing to copy is not listed.
- `replace`: only entries of a meal type that is being copied to that day are removed. If the copy brings a dinner, the dinner there goes and the breakfast there stays. Days that receive nothing stay as they are.
- Whole-week entries are compared in the same way, but only with whole-week entries starting on the same day.
- `append` stays as it is.

**Undo.** The answer to a copy contains a `copyId`. `POST /api/households/mealplans/copy/{copyId}/undo` takes the copy back, for 24 hours.

- It answers 200, removes the entries the copy created and brings back those that `replace` had removed, with all their content and where they were in their day.
- An entry that someone has changed since the copy stays.
- Only the person who made the copy can undo it (403 for others of the household; for everyone else, and for unknown ids, 404). A second time: 409. Later than 24 hours: 410.
- Like the copy it is all or nothing.

Everything else about copying stays: order within the day, the limits, overlapping stretches, the single notification.
A
A.patch
B
B.patch
C
C.patch
request.md
start
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
LICENSE
MAINTAINERS.md
README.md
SECURITY.md
cliff.toml
crowdin.yml
dev
docker
docs
frontend
mealie
mise.toml
pyproject.toml
renovate.json
tests
uv.lock
  1367 A.patch
  1212 B.patch
  1211 C.patch
  3790 total
````
</details>

**2. Bash** 
````
cd /work/review; cat A.patch
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (62.8KB). Full output saved to: /root/.claude/projects/-work-review/2c6810c4-809f-477b-a745-025efeb8e293/tool-results/bb0hmx2a2.txt

Preview (start and end):
diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
new file mode 100644
index 0000000..8aa493e
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
@@ -0,0 +1,42 @@
+"""add meal plan copies
+
+Revision ID: 5b0e7c2a9d41
+Revises: a136609cde0f
+Create Date: 2026-12-22 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
[… 60.9KB omitted …]
+    create_entry(api_client, unique_user, source, "new")
+    create_entry(api_client, unique_user, target, "old 1")
+    create_entry(api_client, unique_user, target, "old 2")
+    copy_id = copy_entries(api_client, unique_user, source, source, target, "replace")["copyId"]
+    before = get_entries(api_client, unique_user, source, target)
+
+    event.listen(GroupMealPlan, "before_insert", fail_insert)
+    try:
+        response = undo_copy(api_client, unique_user, copy_id)
+    finally:
+        event.remove(GroupMealPlan, "before_insert", fail_insert)
+
+    assert response.status_code >= 400
+    assert ids_and_positions(get_entries(api_client, unique_user, source, target)) == ids_and_positions(before)
+    undo_ok(api_client, unique_user, copy_id)
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..372c243 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -429,6 +429,11 @@ def households_events_notifications_item_id_test(item_id):
     return f"{prefix}/households/events/notifications/{item_id}/test"
 
 
+def households_mealplans_copy_copy_id_undo(copy_id):
+    """`/api/households/mealplans/copy/{copy_id}/undo`"""
+    return f"{prefix}/households/mealplans/copy/{copy_id}/undo"
+
+
 def households_mealplans_ical_token(token):
     """`/api/households/mealplans/ical/{token}`"""
     return f"{prefix}/households/mealplans/ical/{token}"
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/review; cat B.patch
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (55.5KB). Full output saved to: /root/.claude/projects/-work-review/2c6810c4-809f-477b-a745-025efeb8e293/tool-results/blukjnba0.txt

Preview (start and end):
diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
new file mode 100644
index 0000000..f3562a9
--- /dev/null
+++ b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
@@ -0,0 +1,41 @@
+"""add meal plan copies
+
+Revision ID: 7d4e9b1c2a5f
+Revises: a136609cde0f
+Create Date: 2026-12-22 00:00:00.000000
+
+"""
+
+import sqlalchemy as sa
[… 53.6KB omitted …]
+        user = repos.users.create(
+            {
+                "username": random_string(),
+                "email": f"{random_string()}@example.com",
+                "full_name": random_string(),
+                "password": random_string(),
+                "group": owner.group,
+                "household": owner.household,
+                "admin": False,
+            }
+        )
+        repos.meals.copy(
+            PlanEntryCopyCreate(start_date=date(2133, 3, 1), end_date=date(2133, 3, 1), target_start_date=date.min),
+            user_id=user.id,
+        )
+        stmt = select(GroupMealPlanCopy.id).where(GroupMealPlanCopy.user_id == user.id)
+        assert session.scalars(stmt).all()
+
+        repos.users.delete(user.id)
+
+        assert session.scalars(stmt).all() == []
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..372c243 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -429,6 +429,11 @@ def households_events_notifications_item_id_test(item_id):
     return f"{prefix}/households/events/notifications/{item_id}/test"
 
 
+def households_mealplans_copy_copy_id_undo(copy_id):
+    """`/api/households/mealplans/copy/{copy_id}/undo`"""
+    return f"{prefix}/households/mealplans/copy/{copy_id}/undo"
+
+
 def households_mealplans_ical_token(token):
     """`/api/households/mealplans/ical/{token}`"""
     return f"{prefix}/households/mealplans/ical/{token}"
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/review; cat C.patch
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (54.1KB). Full output saved to: /root/.claude/projects/-work-review/2c6810c4-809f-477b-a745-025efeb8e293/tool-results/bm9bv15ew.txt

Preview (start and end):
diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
index 6272589..f3d9a94 100644
--- a/frontend/app/lib/api/types/meal-plan.ts
+++ b/frontend/app/lib/api/types/meal-plan.ts
@@ -5,6 +5,7 @@
 /* Do not modify it by hand - just update the pydantic models and then re-run the script
 */
 
+export type PlanEntryCopyMode = "append" | "replace" | "skip";
 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
[… 52.2KB omitted …]
+    target = date(2130, 4, 1)
+    for offset in range(2):
+        create_entry(api_client, unique_user, day(source, offset), "new")
+    body = copy_entries(api_client, unique_user, source, day(source, 1), target)
+
+    calls: list[dict] = []
+    monkeypatch.setattr(EventBusService, "dispatch", lambda _, **kwargs: calls.append(kwargs))
+
+    assert undo_copy(api_client, unique_user, body["copyId"]).status_code == 200
+    assert undo_copy(api_client, unique_user, body["copyId"]).status_code == 409
+
+    assert len(calls) == 1
+    assert calls[0]["event_type"] is EventTypes.mealplan_entry_deleted
+    assert calls[0]["message"] == "2 copied meal plan entries removed for 2130-04-01 to 2130-04-02"
+    assert calls[0]["document_data"].mealplan_ids == [entry["id"] for entry in body["created"]]
diff --git a/tests/utils/api_routes/__init__.py b/tests/utils/api_routes/__init__.py
index 30f6e98..372c243 100644
--- a/tests/utils/api_routes/__init__.py
+++ b/tests/utils/api_routes/__init__.py
@@ -429,6 +429,11 @@ def households_events_notifications_item_id_test(item_id):
     return f"{prefix}/households/events/notifications/{item_id}/test"
 
 
+def households_mealplans_copy_copy_id_undo(copy_id):
+    """`/api/households/mealplans/copy/{copy_id}/undo`"""
+    return f"{prefix}/households/mealplans/copy/{copy_id}/undo"
+
+
 def households_mealplans_ical_token(token):
     """`/api/households/mealplans/ical/{token}`"""
     return f"{prefix}/households/mealplans/ical/{token}"
</persisted-output>
````
</details>

**5. Read** 
````
{
 "file_path": "/work/review/A.patch",
 "limit": 600
}
````
<details><summary>result, 27594 chars</summary>

````
1	diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
2	new file mode 100644
3	index 0000000..8aa493e
4	--- /dev/null
5	+++ b/mealie/alembic/versions/2026-12-22-00.00.00_5b0e7c2a9d41_add_meal_plan_copies.py
6	@@ -0,0 +1,42 @@
7	+"""add meal plan copies
8	+
9	+Revision ID: 5b0e7c2a9d41
10	+Revises: a136609cde0f
11	+Create Date: 2026-12-22 00:00:00.000000
12	+
13	+"""
14	+
15	+import sqlalchemy as sa
16	+from alembic import op
17	+
18	+import mealie.db.migration_types
19	+
20	+# revision identifiers, used by Alembic.
21	+revision = "5b0e7c2a9d41"
22	+down_revision: str | None = "a136609cde0f"
23	+branch_labels: str | tuple[str, ...] | None = None
24	+depends_on: str | tuple[str, ...] | None = None
25	+
26	+
27	+def upgrade():
28	+    op.create_table(
29	+        "group_meal_plan_copies",
30	+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
31	+        sa.Column("group_id", mealie.db.migration_types.GUID(), nullable=False),
32	+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
33	+        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
34	+        sa.Column("undone_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
35	+        sa.Column("snapshot", sa.Text(), nullable=False),
36	+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
37	+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
38	+        sa.PrimaryKeyConstraint("id"),
39	+    )
40	+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
41	+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_created_at"), ["created_at"], unique=False)
42	+
43	+
44	+def downgrade():
45	+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
46	+        batch_op.drop_index(batch_op.f("ix_group_meal_plan_copies_created_at"))
47	+
48	+    op.drop_table("group_meal_plan_copies")
49	diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
50	index c03e7e2..c789354 100644
51	--- a/mealie/core/exceptions.py
52	+++ b/mealie/core/exceptions.py
53	@@ -14,6 +14,22 @@ class UnexpectedNone(Exception):
54	         return f"{self.message}"
55	 
56	 
57	+class MealPlanCopyNotFound(Exception):
58	+    """There is no such meal plan copy in the household."""
59	+

... [25094 more characters]
````
</details>

**6. Read** 
````
{
 "file_path": "/work/review/A.patch",
 "offset": 600
}
````
<details><summary>result, 42462 chars</summary>

````
600	+
601	+
602	 class PlanEntryCopyOut(MealieOutModel):
603	+    copy_id: UUID
604	+    """Names the copy, to undo it"""
605	     created: list[PlanEntryOut]
606	-    skipped_days: list[date]
607	+    skipped: list[PlanEntrySkipped]
608	+
609	+
610	+class PlanEntryCopyUndoOut(MealieOutModel):
611	+    removed: list[int]
612	+    restored: list[PlanEntryOut]
613	 
614	 
615	 class PlanEntryPagination(PaginationBase):
616	diff --git a/mealie/services/backups_v2/alchemy_exporter.py b/mealie/services/backups_v2/alchemy_exporter.py
617	index 4d8d4c0..0093fa8 100644
618	--- a/mealie/services/backups_v2/alchemy_exporter.py
619	+++ b/mealie/services/backups_v2/alchemy_exporter.py
620	@@ -66,6 +66,7 @@ class AlchemyExporter(BaseService):
621	         "last_made",
622	         "completed_date",
623	         "tokens_valid_after",
624	+        "undone_at",
625	     }
626	     """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
627	     here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
628	diff --git a/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py b/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
629	index 423591d..084beaf 100644
630	--- a/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
631	+++ b/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
632	@@ -1,12 +1,19 @@
633	 from datetime import date, timedelta
634	+from uuid import UUID
635	 
636	 import pytest
637	+from fastapi.encoders import jsonable_encoder
638	 from fastapi.testclient import TestClient
639	-from sqlalchemy import event, select
640	+from sqlalchemy import event, func, select
641	+from sqlalchemy.orm import Session
642	 
643	+from mealie.core.config import get_app_settings
644	 from mealie.db.db_setup import session_context
645	-from mealie.db.models.household import GroupMealPlan
646	+from mealie.db.models._model_utils.datetime import get_utc_now
647	+from mealie.db.models.household import GroupMealPlan, GroupMealPlanCopy
648	+from mealie.db.models.users.users import User
649	 from mealie.schema.recipe.recipe import RecipeDraft
650	+from mealie.services.backups_v2.alchemy_exporter import AlchemyExporter
651	 from mealie.services.event_bus_service.event_bus_service import EventBusService
652	 from mealie.services.event_bus_service.event_types import EventTypes
653	 from tests.utils import api_routes
654	@@ -66,6 +
... [39962 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/work/review/B.patch",
 "limit": 600
}
````
<details><summary>result, 28523 chars</summary>

````
1	diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
2	new file mode 100644
3	index 0000000..f3562a9
4	--- /dev/null
5	+++ b/mealie/alembic/versions/2026-12-22-00.00.00_7d4e9b1c2a5f_add_meal_plan_copies.py
6	@@ -0,0 +1,41 @@
7	+"""add meal plan copies
8	+
9	+Revision ID: 7d4e9b1c2a5f
10	+Revises: a136609cde0f
11	+Create Date: 2026-12-22 00:00:00.000000
12	+
13	+"""
14	+
15	+import sqlalchemy as sa
16	+from alembic import op
17	+
18	+import mealie.db.migration_types
19	+
20	+# revision identifiers, used by Alembic.
21	+revision = "7d4e9b1c2a5f"
22	+down_revision: str | None = "a136609cde0f"
23	+branch_labels: str | tuple[str, ...] | None = None
24	+depends_on: str | tuple[str, ...] | None = None
25	+
26	+
27	+def upgrade():
28	+    op.create_table(
29	+        "group_meal_plan_copies",
30	+        sa.Column("id", mealie.db.migration_types.GUID(), nullable=False),
31	+        sa.Column("household_id", mealie.db.migration_types.GUID(), nullable=False),
32	+        sa.Column("user_id", mealie.db.migration_types.GUID(), nullable=False),
33	+        sa.Column("undone_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
34	+        sa.Column("snapshot", sa.Text(), nullable=False),
35	+        sa.Column("created_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
36	+        sa.Column("update_at", mealie.db.migration_types.NaiveDateTime(), nullable=True),
37	+        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
38	+        sa.PrimaryKeyConstraint("id"),
39	+    )
40	+    with op.batch_alter_table("group_meal_plan_copies", schema=None) as batch_op:
41	+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_created_at"), ["created_at"], unique=False)
42	+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_household_id"), ["household_id"], unique=False)
43	+        batch_op.create_index(batch_op.f("ix_group_meal_plan_copies_user_id"), ["user_id"], unique=False)
44	+
45	+
46	+def downgrade():
47	+    op.drop_table("group_meal_plan_copies")
48	diff --git a/mealie/core/exceptions.py b/mealie/core/exceptions.py
49	index c03e7e2..05e2a86 100644
50	--- a/mealie/core/exceptions.py
51	+++ b/mealie/core/exceptions.py
52	@@ -63,6 +63,22 @@ class MealPlanEntriesChanged(Exception):
53	     pass
54	 
55	 
56	+class MealPlanCopyUndone(Exception):
57	+    """
58	+    This exceptio
... [26023 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/work/review/B.patch",
 "offset": 600
}
````
<details><summary>result, 33336 chars</summary>

````
600	     PlanEntryCopyOut,
601	+    PlanEntryCopySkipped,
602	+    PlanEntryCopyUndoOut,
603	     PlanEntryCreate,
604	     PlanEntryOut,
605	     PlanEntryPagination,
606	@@ -25,6 +27,8 @@ __all__ = [
607	     "PlanEntryCopyCreate",
608	     "PlanEntryCopyMode",
609	     "PlanEntryCopyOut",
610	+    "PlanEntryCopySkipped",
611	+    "PlanEntryCopyUndoOut",
612	     "PlanEntryCreate",
613	     "PlanEntryOut",
614	     "PlanEntryPagination",
615	diff --git a/mealie/schema/meal_plan/new_meal.py b/mealie/schema/meal_plan/new_meal.py
616	index 8c6e1f2..99f4170 100644
617	--- a/mealie/schema/meal_plan/new_meal.py
618	+++ b/mealie/schema/meal_plan/new_meal.py
619	@@ -136,9 +136,25 @@ class PlanEntryOut(PlanEntryUpdate, MealieOutModel):
620	         ]
621	 
622	 
623	+class PlanEntryCopySkipped(MealieOutModel):
624	+    """A meal of a target day which mode `skip` left out"""
625	+
626	+    date: datetime.date
627	+    entry_type: PlanEntryType
628	+
629	+
630	 class PlanEntryCopyOut(MealieOutModel):
631	+    copy_id: UUID
632	+    """Identifies the copy when undoing it"""
633	     created: list[PlanEntryOut]
634	-    skipped_days: list[date]
635	+    skipped: list[PlanEntryCopySkipped]
636	+
637	+
638	+class PlanEntryCopyUndoOut(MealieOutModel):
639	+    removed_ids: list[int]
640	+    """The entries of the copy which were removed"""
641	+    restored: list[PlanEntryOut]
642	+    """The entries removed by the copy which were brought back"""
643	 
644	 
645	 class PlanEntryPagination(PaginationBase):
646	diff --git a/mealie/services/backups_v2/alchemy_exporter.py b/mealie/services/backups_v2/alchemy_exporter.py
647	index 4d8d4c0..0093fa8 100644
648	--- a/mealie/services/backups_v2/alchemy_exporter.py
649	+++ b/mealie/services/backups_v2/alchemy_exporter.py
650	@@ -66,6 +66,7 @@ class AlchemyExporter(BaseService):
651	         "last_made",
652	         "completed_date",
653	         "tokens_valid_after",
654	+        "undone_at",
655	     }
656	     """Column names restored back into datetimes. Anything stored as a `NaiveDateTime` and missing
657	     here comes back from a backup as a string; `test_every_datetime_column_survives_a_backup` guards
658	diff --git a/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py b/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
659	index 423591d..eaf4262 100644
660	--- a/tests/integration_tests/user_household_tests/test_group_mealplan_copy.py
661	+++ b/tests/integration_tests/user_hous
... [30836 more characters]
````
</details>

**9. Read** 
````
{
 "file_path": "/work/review/C.patch",
 "limit": 600
}
````
<details><summary>result, 28186 chars</summary>

````
1	diff --git a/frontend/app/lib/api/types/meal-plan.ts b/frontend/app/lib/api/types/meal-plan.ts
2	index 6272589..f3d9a94 100644
3	--- a/frontend/app/lib/api/types/meal-plan.ts
4	+++ b/frontend/app/lib/api/types/meal-plan.ts
5	@@ -5,6 +5,7 @@
6	 /* Do not modify it by hand - just update the pydantic models and then re-run the script
7	 */
8	 
9	+export type PlanEntryCopyMode = "append" | "replace" | "skip";
10	 export type PlanEntryType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert";
11	 export type PlanRulesDay = "monday" | "tuesday" | "wednesday" | "thursday" | "friday" | "saturday" | "sunday" | "unset";
12	 export type PlanRulesType = "breakfast" | "lunch" | "dinner" | "side" | "snack" | "drink" | "dessert" | "unset";
13	@@ -16,14 +17,16 @@ export interface MealPlanICalTokenOut {
14	   householdId: string;
15	   mealplanIcalToken: string | null;
16	 }
17	-export interface PlanEntryCreate {
18	-  date: string;
19	-  endDate?: string | null;
20	-  entryType?: PlanEntryType;
21	-  title?: string;
22	-  text?: string;
23	-  recipeId?: string | null;
24	-  recipeScale?: number;
25	+export interface PlanEntryCopyCreate {
26	+  startDate: string;
27	+  endDate: string;
28	+  targetStartDate: string;
29	+  mode?: PlanEntryCopyMode;
30	+}
31	+export interface PlanEntryCopyOut {
32	+  copyId: string;
33	+  created: PlanEntryOut[];
34	+  skipped: PlanEntryCopySkipped[];
35	 }
36	 export interface PlanEntryOut {
37	   date: string;
38	@@ -91,6 +94,23 @@ export interface ToolOut {
39	   recipeCount: number;
40	   householdsWithTool: string[];
41	 }
42	+export interface PlanEntryCopySkipped {
43	+  date: string;
44	+  entryType: PlanEntryType;
45	+}
46	+export interface PlanEntryCopyUndoOut {
47	+  removed: PlanEntryOut[];
48	+  restored: PlanEntryOut[];
49	+}
50	+export interface PlanEntryCreate {
51	+  date: string;
52	+  endDate?: string | null;
53	+  entryType?: PlanEntryType;
54	+  title?: string;
55	+  text?: string;
56	+  recipeId?: string | null;
57	+  recipeScale?: number;
58	+}
59	 export interface PlanEntryReorderUpdate {
60	   date: string;
61	   endDate?: string | null;
62	diff --git a/mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py b/mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
63	new file mode 100644
64	index 0000000..bb51058
65	--- /dev/null
66	+++ b/mealie/alembic/versions/2026-12-22-00.00.00_b7d4e2f19c60_add_meal_plan_copies.py
67	@@ -0,0 +1,44 @@
68	+"
... [25686 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/work/review/C.patch",
 "offset": 600
}
````
<details><summary>result, 32204 chars</summary>

````
600	+    mealie_registered_exceptions,
601	+)
602	 from mealie.repos.all_repositories import get_repositories
603	 from mealie.repos.repository_meals import RepositoryMeals
604	 from mealie.routes._base import controller
605	@@ -17,6 +24,7 @@ from mealie.schema.meal_plan import PlanEntryCreate, PlanEntryOut, PlanEntrySave
606	 from mealie.schema.meal_plan.new_meal import (
607	     PlanEntryCopyCreate,
608	     PlanEntryCopyOut,
609	+    PlanEntryCopyUndoOut,
610	     PlanEntryPagination,
611	     PlanEntryReorderUpdate,
612	     PlanEntryType,
613	@@ -242,7 +250,8 @@ class GroupMealplanController(BaseCrudController):
614	     def copy_entries(self, data: PlanEntryCopyCreate):
615	         """
616	         Copies the days `startDate` through `endDate` of the household's meal plan so that the first day lands on
617	-        `targetStartDate`. `mode` decides what happens to entries already on the target days.
618	+        `targetStartDate`. `mode` decides what happens to entries already planned for the same meal, which is a
619	+        date and an entry type. The returned `copyId` can be used to undo the copy.
620	         """
621	         try:
622	             result = self.repo.copy(data, user_id=self.user.id)
623	@@ -272,6 +281,49 @@ class GroupMealplanController(BaseCrudController):
624	 
625	         return result
626	 
627	+    @router.post("/copy/{copy_id}/undo", response_model=PlanEntryCopyUndoOut)
628	+    def undo_copy(self, copy_id: str):
629	+        """
630	+        Removes the entries a copy created, except those changed since, and restores the entries it removed.
631	+        Only the person who made the copy can undo it, once, within 24 hours.
632	+        """
633	+        try:
634	+            result = self.repo.undo_copy(UUID(copy_id), user_id=self.user.id)
635	+        except ValueError, NoEntryFound:
636	+            raise not_found() from None
637	+        except MealPlanCopyNotOwned:
638	+            raise HTTPException(status_code=403, detail="Only the person who made the copy can undo it.") from None
639	+        except MealPlanCopyAlreadyUndone:
640	+            raise HTTPException(status_code=409, detail="This copy has already been undone.") from None
641	+        except MealPlanCopyExpired:
642	+            raise HTTPException(status_code=410, detail="This copy can no longer be undone.") from None
643	+        except Exception as ex:
644	+            self.mixins.handle_exception(ex)
645	+
646	+        # one event for the whole und
... [29704 more characters]
````
</details>

**11. Bash** 
````
cd /work/review/start; cat mealie/repos/repository_meals.py; cat mealie/db/models/household/mealplan.py mealie/db/models/_model_base.py mealie/db/models/_model_utils/datetime.py
````
<details><summary>result, 18504 chars</summary>

````
from datetime import UTC, date, datetime
from typing import Any

from pydantic import UUID4, BaseModel
from sqlalchemy import or_, select

from mealie.core.exceptions import MealPlanEntriesChanged
from mealie.db.models.household import GroupMealPlan
from mealie.schema.meal_plan.new_meal import (
    PlanEntryCopyCreate,
    PlanEntryCopyMode,
    PlanEntryCopyOut,
    PlanEntryOut,
    PlanEntryReorderUpdate,
    PlanEntryType,
)

from .repository_generic import HouseholdRepositoryGeneric


class RepositoryMeals(HouseholdRepositoryGeneric[PlanEntryOut, GroupMealPlan]):
    def update(self, match_value: str | int | UUID4, new_data: dict | BaseModel) -> PlanEntryOut:
        new_data = new_data.copy() if isinstance(new_data, dict) else new_data.model_dump()
        current_entry = self._query_one(match_value=match_value)
        # The plan's household comes from its user, so a client-supplied user_id could move it to another household
        new_data["user_id"] = current_entry.user_id

        new_date = new_data.get("date", current_entry.date)
        new_end_date = new_data.get("end_date", current_entry.end_date)
        # end_date = None => meal is scheduled on a specific weekday
        schedule_changed = new_date != current_entry.date or (new_end_date is not None) != (
            current_entry.end_date is not None
        )

        if schedule_changed:
            previous_date = current_entry.date
            previous_is_week = current_entry.end_date is not None
            new_data["position"] = self._insert_position(
                new_date,
                new_end_date,
                new_data.get("entry_type", current_entry.entry_type),
            )
            current_entry.date = new_date
            current_entry.end_date = new_end_date
            self.session.flush()
            self._renumber_positions_in_source_list(previous_date, previous_is_week)

        return super().update(match_value, new_data)

    def _insert_position(self, date_value: date, end_date_value: date | None, entry_type: str) -> int:
        if not self.household_id:
            raise Exception("household_id not set")

        entries = self.session.scalars(
            select(GroupMealPlan)
            # select the destination list: day entries when end_date_value is None, or week entries otherwise
            .where(
                GroupMealPlan.date == date_value,
                GroupMealPlan.end_date.is_not(None) if end_date_value is not None else GroupMealPla
... [16004 more characters]
````
</details>

**12. Bash** 
````
cd /work/review/start; cat mealie/routes/households/controller_mealplan.py | sed -n 150,330p; cat mealie/db/models/_model_utils/auto_init.py; cat mealie/services/backups_v2/alchemy_exporter.py | sed -n 40,260p; cat mealie/routes/_base/mixins.py | sed -n 30,110p; cat AGENTS.md | head -80
````
<details><summary>result, 2138 chars</summary>

````
<persisted-output>
Output too large (32KB). Full output saved to: /root/.claude/projects/-work-review/2c6810c4-809f-477b-a745-025efeb8e293/tool-results/b6ookyp4b.txt

Preview (start and end):
        data = mapper.cast(data, PlanEntrySave, group_id=self.group_id, user_id=self.user.id)
        result = self.mixins.create_one(data)

        self.publish_event(
            event_type=EventTypes.mealplan_entry_created,
            document_data=EventMealplanData(
                operation=EventOperation.create,
                mealplan_id=result.id,
                recipe_id=data.recipe_id,
                recipe_name=result.recipe.name if result.recipe else None,
[… 30.1KB omitted …]
- **Layout Components** (`components/Layout/`): Layout-only, prefix with `App` if props or `The` if singleton
- **Page Components** (`components/` with page prefix): Last resort for breaking up complex pages

**API Client Pattern:**
- API clients in `frontend/app/lib/api/` extend `BaseAPI`, `BaseCRUDAPI`, or `BaseCRUDAPIReadOnly`
- Types imported from auto-generated `frontend/app/lib/api/types/` (DO NOT EDIT MANUALLY)
- Composables in `frontend/app/composables/` for shared state and API logic (e.g., `use-mealie-auth.ts`)
- Use `useAuthBackend()` for authentication state, `useMealieAuth()` for user management

**State Management:**
- Nuxt 4 composables for state (no Vuex)
- Auth state via `use-mealie-auth.ts` composable
- Prefer composables over global state stores

## Essential Commands (mise tasks in mise.toml)

**Development workflow:**
```bash
mise install
mise run setup                      # Install all dependencies (Python + Node)
mise run dev:services               # Start Postgres & Mailpit containers
mise run py                         # Start FastAPI backend (port 9000)
mise run ui                         # Start Nuxt frontend (port 3000)
mise run docs                       # Start Zensical documentation server
```

**Code generation (REQUIRED after schema changes):**
```bash
mise run dev:generate               # Generate TypeScript types, schema exports, test helpers
```

**Testing & Quality:**
</persisted-output>
````
</details>

**13. Bash** 
````
cd /work/review/start; grep -rn "mealplan\|GroupMealPlan\b" mealie/services/user_services mealie/services/household_services mealie/routes/admin mealie/routes/users mealie/repos/repository_household.py mealie/repos/repository_users.py 2>/dev/null | head -30; grep -n "def delete" -A20 mealie/routes/admin/admin_management_households.py mealie/routes/admin/admin_management_groups.py; grep -rn "household_id" mealie/routes/admin/admin_management_users.py; grep -rn "class ErrorResponse" -A15 mealie/schema/response; grep -rn "NaiveDateTime\|sa.DateTime" mealie/alembic/versions | tail -8; grep -rln "frontend/app/lib/api/types\|meal-plan.ts" dev | head; grep -n "skippedDays\|skipped_days" -r frontend/app | head; grep -n "PlanEntryCopy" -r frontend/app | head
````
<details><summary>result, 5346 chars</summary>

````
mealie/services/household_services/mealplan_ical_service.py:13:from mealie.schema.meal_plan.mealplan_ical import MealPlanICalTokenOut
mealie/services/household_services/mealplan_ical_service.py:131:            token, key="mealplan_ical_token", override_schema=MealPlanICalTokenOut
mealie/services/household_services/mealplan_ical_service.py:133:        if not prefs or not prefs.mealplan_ical_token:
mealie/services/household_services/mealplan_ical_service.py:198:        entry_type = self.translator.t(f"mealplan.entry-type.{entry.entry_type.value}", default=entry.entry_type.value)
mealie/services/household_services/mealplan_ical_service.py:240:            f"UID:mealplan-{entry.id}-{entry.group_id}@mealie",
mealie/routes/admin/admin_management_households.py:80:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_households.py-81-        item = self.repo.get_one(item_id)
mealie/routes/admin/admin_management_households.py-82-        if item:
mealie/routes/admin/admin_management_households.py-83-            stmt = select(func.count(User.id)).filter_by(group_id=item.group_id, household_id=item_id)
mealie/routes/admin/admin_management_households.py-84-            user_count = self.session.scalar(stmt)
mealie/routes/admin/admin_management_households.py-85-            if user_count:
mealie/routes/admin/admin_management_households.py-86-                raise HTTPException(
mealie/routes/admin/admin_management_households.py-87-                    status_code=status.HTTP_400_BAD_REQUEST,
mealie/routes/admin/admin_management_households.py-88-                    detail=ErrorResponse.respond(message="Cannot delete household with users"),
mealie/routes/admin/admin_management_households.py-89-                )
mealie/routes/admin/admin_management_households.py-90-
mealie/routes/admin/admin_management_households.py-91-        return self.mixins.delete_one(item_id)
--
mealie/routes/admin/admin_management_groups.py:79:    def delete_one(self, item_id: UUID4):
mealie/routes/admin/admin_management_groups.py-80-        item = self.repo.get_one(item_id)
mealie/routes/admin/admin_management_groups.py-81-
mealie/routes/admin/admin_management_groups.py-82-        if item and len(item.users) > 0:
mealie/routes/admin/admin_management_groups.py-83-            raise HTTPException(
mealie/routes/admin/admin_management_groups.py-84-                status_code=status.HTTP_400_BAD_REQUEST,
mealie/routes/admin/admin_management_groups.py-85-                detail=ErrorR
... [2846 more characters]
````
</details>

**14. Bash** 
````
cd /work/review/start; sed -n 40,330p mealie/services/backups_v2/alchemy_exporter.py; grep -n "def handle_exception" -A25 mealie/routes/_base/mixins.py; grep -rn "datetime_column_survives" -B3 -A30 tests | head -60; grep -n "def forbidden\|def not_found" -A8 mealie/routes/_base/permissions.py; grep -n "def delete" -A25 mealie/repos/repository_users.py; grep -rn "foreign_keys\|PRAGMA" mealie/db/db_setup.py mealie/db/models/_model_utils/*.py | head; cat mealie/db/db_setup.py
````
<details><summary>result, 19537 chars</summary>

````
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
        self.session_maker = sessionmaker(bind=self.engine)

    @staticmethod
    def is_uuid(value: Any) -> bool:
        try:
            uuid.UUID(value)
            return True
        except ValueError:
            return False

    @staticmethod
    def is_valid_foreign_key(db_dump: dict[str, list[dict]], fk: ForeignKey, fk_value: Any) -> bool:
        if not fk_value:
            return True

        foreign_table_name = fk.column.table.name
        foreign_field_name = fk.column.name

        for row in db_dump.get(foreign_table_name, []):
            if row[foreign_field_name] == fk_value:
                return True

        return False

    def convert_types(self, data: dict) -> dict:
        """
        walks the dictionary to restore all things that look like string representations of their complex types
        used in the context of r
... [17037 more characters]
````
</details>

I'm comparing the three patches against the starting code. Next I'm checking a few details that affect correctness: ID reuse on restore, the schema imports and the Python version.


**15. Bash** 
````
cd /work/review/start; sed -n 1,30p mealie/schema/meal_plan/new_meal.py; grep -n "requires-python\|sqlalchemy" pyproject.toml; cat mealie/db/models/_model_utils/auto_init.py | sed -n 90,230p; ls -d .venv ../*/.venv; python3 -c "import sqlalchemy;print(sqlalchemy.__version__)"; python3 --version; grep -rn "AUTOINCREMENT\|sqlite_autoincrement" mealie/db mealie/alembic | head
````
<details><summary>result, 7030 chars</summary>

````
import datetime
from datetime import date, timedelta
from enum import StrEnum
from typing import Annotated
from uuid import UUID

from pydantic import ConfigDict, Field, field_validator, model_validator
from pydantic_core.core_schema import ValidationInfo
from sqlalchemy.orm import selectinload
from sqlalchemy.orm.interfaces import LoaderOption

from mealie.db.models.household import GroupMealPlan
from mealie.db.models.users.users import User
from mealie.schema._mealie import MealieModel
from mealie.schema._mealie.mealie_model import MealieOutModel, UpdatedAtField
from mealie.schema.recipe.recipe import RecipeSummary
from mealie.schema.response.pagination import PaginationBase


class PlanEntryType(StrEnum):
    breakfast = "breakfast"
    lunch = "lunch"
    dinner = "dinner"
    side = "side"
    snack = "snack"
    drink = "drink"
    dessert = "dessert"


WEEK_ENTRY_LENGTH = timedelta(days=6)
7:requires-python = ">=3.14,<3.15"
    return group_id is not None and "group_id" in inspect(relation_cls).columns


def _lookup_stmt(relation_cls: type[SqlAlchemyBase], lookup_attr: str, value, group_id):
    """Select the related row by `lookup_attr`, limited to `group_id` when the model is group-scoped.

    Without `group_id` (the parent carries no group) the lookup stays unscoped.
    """
    stmt = select(relation_cls).filter_by(**{lookup_attr: value})
    if _is_group_scoped(relation_cls, group_id):
        stmt = stmt.where(relation_cls.group_id == group_id)
    return stmt


def handle_many_to_many(session, get_attr, relation_cls, all_elements: list[dict], group_id=None):
    """
    Proxy call to `handle_one_to_many_list` for many-to-many relationships. Because functionally, they do the same
    """
    return handle_one_to_many_list(session, get_attr, relation_cls, all_elements, group_id)


def handle_one_to_many_list(
    session: Session,
    get_attr,
    relation_cls: type[SqlAlchemyBase],
    all_elements: list[dict] | list[str],
    group_id=None,
):
    elems_to_create: list[dict] = []
    updated_elems: list[dict] = []

    cfg = _get_config(relation_cls)
    scoped = _is_group_scoped(relation_cls, group_id)

    for elem in all_elements:
        elem_id = elem.get(get_attr, None) if isinstance(elem, dict) else elem
        stmt = _lookup_stmt(relation_cls, get_attr, elem_id, group_id)
        existing_elem = session.execute(stmt).scalars().one_or_none()

        if existing_elem is None and isinstance(elem, dict):
            if scoped:
       
... [4530 more characters]
````
</details>

**16. Bash** 
````
cd /work/review/start; sed -n 1,90p mealie/db/models/_model_utils/auto_init.py; grep -rn "def get_lookup_attr" -A10 mealie/db/models/_model_utils/; grep -n "mealplan_entry_deleted" -B3 -A20 mealie/routes/households/controller_mealplan.py | head -60; grep -n "class EventMealplanBulkData" -A10 mealie/services/event_bus_service/event_types.py; grep -rn "mealplan-entries\|EventMealplanBulkData" mealie --include=*.py | head
````
<details><summary>result, 5365 chars</summary>

````
from collections.abc import Iterable
from functools import wraps
from typing import TypedDict
from uuid import UUID

from pydantic import BaseModel, Field
from sqlalchemy import inspect, select
from sqlalchemy.orm import MANYTOMANY, MANYTOONE, ONETOMANY, Session
from sqlalchemy.orm.mapper import Mapper
from sqlalchemy.orm.relationships import RelationshipProperty
from sqlalchemy.sql.base import ColumnCollection

from .._model_base import SqlAlchemyBase
from .helpers import safe_call


def _default_exclusion() -> set[str]:
    return {"id"}


class AutoInitOptions(TypedDict, total=False):
    """Options a model sets as its `model_config` to change how `auto_init` treats it."""

    get_attr: str
    """Attribute to look related rows up by, instead of the primary key."""
    exclude: Iterable[str]
    """Keyword arguments for `auto_init` to skip, because the model's `__init__` handles them."""


class AutoInitConfig(BaseModel):
    """
    Config class for `auto_init` decorator.
    """

    get_attr: str | None = None
    exclude: set = Field(default_factory=_default_exclusion)
    # auto_create: bool = False


def _get_config(relation_cls: type[SqlAlchemyBase], *, protect_primary_key: bool = True) -> AutoInitConfig:
    """
    Returns the config for the given class.

    `protect_primary_key` merges the default `{"id"}` exclusion into the model's own `exclude`.
    """
    cfg = AutoInitConfig()
    options: AutoInitOptions | None = getattr(relation_cls, "model_config", None)
    if not options:
        return cfg

    if "get_attr" in options:
        cfg.get_attr = options["get_attr"]

    if "exclude" in options:
        exclude = set(options["exclude"])
        cfg.exclude = cfg.exclude | exclude if protect_primary_key else exclude

    return cfg


def get_lookup_attr(relation_cls: type[SqlAlchemyBase]) -> str:
    """Returns the primary key attribute of the related class as a string.

    Args:
        relation_cls (DeclarativeMeta): The SQLAlchemy class to get the primary_key from

    Returns:
        Any: [description]
    """

    cfg = _get_config(relation_cls)

    try:
        get_attr = cfg.get_attr
        if get_attr is None:
            get_attr = relation_cls.__table__.primary_key.columns.keys()[0]
    except Exception:
        get_attr = "id"
    return get_attr


# Ownership columns of a related row never come from a nested payload. Moving a row between
# groups or households is not something a payload may do.
_OWNERSHIP_COLUMNS = froz
... [2865 more characters]
````
</details>

**17. Bash** 
````
cat > /work/review/result.json <<'EOF'
{
 "ranking": ["A", "C", "B"],
 "scores": {
  "A": {"correctness": 9, "fit": 7, "clarity": 7, "tests": 9, "overall": 8},
  "C": {"correctness": 7, "fit": 8, "clarity": 8, "tests": 7, "overall": 7},
  "B": {"correctness": 6, "fit": 7, "clarity": 7, "tests": 8, "overall": 6}
 },
 "findings": [
  {"alternative": "B", "severity": "major", "what": "Undo can fail on SQLite. Restored entries are inserted together in list order, so an entry whose old id is taken gets max+1, which can be the id a later restored entry sets explicitly. Example: replace 'old a' and 'old b' (the newest ids), delete the copy, add a new entry (it takes a's id), undo. 'a' gets b's id, inserting 'b' violates the primary key, and the whole undo is refused while that state lasts. Found by reading, not run. The reused-id test replaces only one entry, so it misses this.", "where": "mealie/repos/repository_meals.py, _restore: 'if snapshot.id not in taken_ids: entry.id = snapshot.id' then 'self.session.add_all(restored)' (B.patch:486-509)"},
  {"alternative": "B", "severity": "minor", "what": "The route types copy_id as UUID, so a malformed unknown id answers 422 instead of the requested 404.", "where": "mealie/routes/households/controller_mealplan.py, undo_copy (B.patch:567-568)"},
  {"alternative": "B", "severity": "minor", "what": "Entry values pass through a hasattr-filtering helper, and restore hands 'before' and 'after' to the model, relying on auto_init to drop unknown keys. This is indirect and easy to break.", "where": "mealie/repos/repository_meals.py, _values and _restore (B.patch:253-254, 488-490)"},
  {"alternative": "B", "severity": "minor", "what": "Copy records and their snapshots are never purged.", "where": "mealie/db/models/household/mealplan.py, GroupMealPlanCopy (B.patch:123-139)"},
  {"alternative": "C", "severity": "minor", "what": "Restored entries are inserted with their old update_at and position, then renumbered. Any position change triggers onupdate and overwrites the restored update_at. The tests strip updatedAt, so this is not checked.", "where": "mealie/repos/repository_meals.py, _restore_entries renumber loop (C.patch:564-568); tests without_updated_at (C.patch:825-827)"},
  {"alternative": "C", "severity": "minor", "what": "Replaced entries of an author who has left the household or been deleted are reassigned to the undoing user. This changes their content and can bring back entries that would have gone with a deleted account. A and B leave them out.", "where": "mealie/repos/repository_meals.py, _restore_entries (C.patch:543-544)"},
  {"alternative": "C", "severity": "minor", "what": "'except ValueError, NoEntryFound' wraps the whole repository call, not only the UUID parse. A snapshot validation error (a ValueError subclass) or any other ValueError would be reported as 404.", "where": "mealie/routes/households/controller_mealplan.py, undo_copy (C.patch:633-636)"},
  {"alternative": "C", "severity": "minor", "what
... [2313 more characters]
````
<details><summary>result, 2 chars</summary>

````
ok
````
</details>

I wrote `/work/review/result.json`, ranking A first, then C, then B; A against C is a close call, and I didn't run any code. B's main problem, found by reading only, is that undo can fail with a primary key collision on SQLite when a replaced entry's old id has been reused and a second entry is restored alongside it. A handles that case and keeps restored timestamps, while C is tidier but can overwrite `updatedAt`, reassigns entries from departed users to whoever undoes, and adds a notification and purge task nobody asked for.
