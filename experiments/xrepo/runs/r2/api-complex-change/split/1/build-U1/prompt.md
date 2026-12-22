You are a developer on the project in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the output of `ursus context` for this work; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units may already be committed.

- Follow the repository's own conventions. Write tests.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.
- Keep a short work log in `/work/handoff/worklog.md`: whenever the spec leaves you without something you need or contradicts itself or the code, or a tool or its docs get in your way, add an entry when it happens: what (node, command), what you wanted instead, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), what you did, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Meal plan copy: meal by meal, and undo):

# MPCOPY [feature]: Copy a stretch of the meal plan

{
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate, deciding meal by meal what happens to entries already there, and the person who made a copy can take it back for 24 hours. Backend only: POST /api/households/mealplans/copy and POST /api/households/mealplans/copy/{copyId}/undo. No frontend UI."
}

Rules: DOM-MEALPLAN [direct], POL-MPCOPY [direct], DEC-MPCOPY-TX [direct]
Contains: API-MPCOPY (POST /api/households/mealplans/copy), API-MPCOPY-UNDO (POST /api/households/mealplans/copy/{copyId}/undo), DEC-MPCOPY-EVENT (One bulk created event for a whole copy, none for an undo), DEC-MPCOPY-MEALS (Meals are compared by date, list and type), DEC-MPCOPY-TX (Copy and undo: one snapshot, one transaction, ORM writes), DEC-MPCOPY-UNDO-MATCH (What counts as a copied entry that someone changed), DEC-MPCOPY-UNDO-RESTORE (How replaced entries come back), DEC-MPCOPY-UNDO-STATUS (Who gets which status from undo), DM-MPCOPY (Copy record: table group_meal_plan_copies), DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership), MPCOPY-01 (Copy shifts every entry and keeps its content), MPCOPY-02 (Copies keep their source order and go after the entries that stay), MPCOPY-03 (Mode replace removes only the meals the copy brings), MPCOPY-04 (Mode skip leaves out the meals the target already has), MPCOPY-05 (Week entries are copied as week entries), MPCOPY-06 (Invalid copy ranges are rejected), MPCOPY-07 (Overlapping ranges copy the plan as it was before), MPCOPY-08 (A failed copy changes nothing), MPCOPY-09 (One notification for the whole copy), MPCOPY-10 (Undo removes the entries the copy created), MPCOPY-11 (Undo keeps copied entries that someone changed), MPCOPY-12 (Undo brings back what replace removed), MPCOPY-13 (Only the maker can undo a copy), MPCOPY-14 (A copy can be undone only once), MPCOPY-15 (A copy can be undone for 24 hours), MPCOPY-16 (A failed undo changes nothing), POL-MPCOPY (Copy stays inside the existing meal plan conventions)

# MPCOPY-01 [behavior]: Copy shifts every entry and keeps its content

{
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields'",
      "asserts": [
        "creates entries (one with a recipe and recipeScale 2.5, one with title and text) on the first and last source day, one entry the day before and one the day after the range, and one entry made by a second user of the same household",
        "it copies with a target in another month and asserts exactly the in-range entries are created with the shifted dates, all listed fields, and userId = the caller."
      ]
    }
  ],
  "constraints": [
    "targetStartDate can be earlier or later than startDate, in the past or future.",
    "A recipe from another household of the group is copied as it is; do not validate or drop it."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited]
Implements: API-MPCOPY, DOM-MEALPLAN (2 hops)
Within: MPCOPY

# MPCOPY-02 [behavior]: Copies keep their source order and go after the entries that stay

{
  "expectation": "Copies of one list keep the relative order (position, then id) of their source list, also when it was arranged by hand. In every mode they come after every entry that stays in the target list, whatever its meal type, and the entries that stay keep their positions.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order'",
      "asserts": [
        "with append, after reordering a source day so that dinner comes before breakfast, GET returns the existing target entries first in their old order and positions, then the copies in the hand-arranged source order",
        "with replace onto a target list [breakfast, dessert] from a source holding one breakfast, GET returns the dessert (position unchanged) before the copied breakfast"
      ]
    }
  ],
  "constraints": [
    "Do not place copies by meal type, and do not put them where replaced entries were. New positions start at (highest position among the entries that stay in that list) + 1, or 0 when none stays."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-MEALS [direct]
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-03 [behavior]: Mode replace removes only the meals the copy brings

{
  "expectation": "With mode replace, the household's existing entries of a meal (same date, day or week list, and entry_type) are removed when the copy adds at least one entry to that meal. Every other entry stays unchanged, including other meal types on the same date and everything on dates that receive nothing. skipped is empty.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace'",
      "asserts": [
        "a target day with breakfast, two dinners and a dessert, receiving one dinner, loses both dinners and keeps breakfast and dessert with the same ids",
        "a target day whose source day is empty keeps all its entries, and copying a completely empty range with replace removes nothing",
        "entries on the days before and after the target stretch stay",
        "skipped is empty"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-MEALS [direct]
Implements: API-MPCOPY, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-04 [behavior]: Mode skip leaves out the meals the target already has

{
  "expectation": "With mode skip, the source entries of a meal (same target date, day or week list, and entry_type) that the household already has on the target are not copied, and the meal is listed in skipped as {date: target date, entryType}. All other source entries are copied, also other meal types of the same date, and existing entries stay unchanged.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip'",
      "asserts": [
        "a target day that has a dinner, receiving two dinners and a breakfast, gets only the breakfast; skipped holds that (date, dinner) once",
        "a free target day gets all its copies and is not listed",
        "an occupied target day whose source day is empty, and an occupied meal type the source day does not have, are not listed",
        "two skipped meals on one date and one on a later date are listed by date and then breakfast before dinner",
        "the existing target entries are unchanged"
      ]
    }
  ],
  "constraints": [
    "A meal with nothing to copy is not listed, even if the target has it."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-MEALS [direct]
Implements: API-MPCOPY, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-05 [behavior]: Week entries are copied as week entries

{
  "expectation": "A week entry whose start date (date) is within startDate..endDate is copied as a week entry, with date and end_date both shifted, also when its week ends after endDate. A week entry that starts before startDate is not copied, even if it overlaps the range. Append and position order apply to the week list of a date separately from its day list. In skip and replace mode, week meals are compared only with week entries starting on the same date, by entry_type.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries'",
      "asserts": [
        "of a week entry starting on the last source day and one starting the day before startDate only the first is created, with endDate = its new date + 6 days",
        "the copied week entry's position counts the week list only",
        "with skip, a week entry and a day entry of the same type on one target date do not block each other's copies; a target week entry of the same type starting that date leaves the week copy out and lists (date, entryType); one of another type does not",
        "with replace, a copied week dinner removes only the week dinner starting on that date: the day dinner, a week lunch on that date and a week dinner starting one day earlier stay; a copied day dinner leaves the week dinner"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-MEALS [direct]
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-06 [behavior]: Invalid copy ranges are rejected

{
  "expectation": "The request answers 422 and changes nothing when endDate is before startDate, when the range holds more than 31 days (endDate - startDate > 30 days), or when targetStartDate + (endDate - startDate) + 6 days is after date.max (9999-12-31). A range of one day and a range of exactly 31 days are accepted.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation'",
      "asserts": [
        "asserts 422 for endDate one day before startDate, for a 32-day range and for targetStartDate 9999-12-31, and 201 for a 1-day and a 31-day range."
      ]
    }
  ],
  "constraints": [
    "Validate in PlanEntryCopyCreate with pydantic validators, so that FastAPI answers 422."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited]
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-07 [behavior]: Overlapping ranges copy the plan as it was before

{
  "expectation": "When source and target days overlap, what is copied is exactly the source content from before the request, in every mode: no copy is copied again, and replace copies an entry even when that entry is itself on a target day and gets removed. In skip mode, whether the target has a meal is judged on the plan from before the request.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_overlapping_ranges'",
      "asserts": [
        "with entries of one meal type titled t1, t2, t3 on days 1-3, copying days 1-3 onto day 2 with replace gives days 1..4 [t1], [t1], [t2], [t3]",
        "with append (fresh dates) [t1], [t2, t1], [t3, t2], [t3]",
        "with skip (fresh dates) only day 4 gets t3 and skipped is that meal type on days 2 and 3"
      ]
    }
  ],
  "constraints": [
    "targetStartDate equal to startDate is valid: append duplicates, replace recreates the entries (the caller becomes their owner), skip copies nothing and lists every meal."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-MEALS [direct]
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-08 [behavior]: A failed copy changes nothing

{
  "expectation": "If any write fails during a copy, the request answers with an error status and the household's plan is exactly as before: no copy exists, no entry that replace removes is gone, and no copy record was stored.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_atomic'",
      "asserts": [
        "with a SQLAlchemy `before_insert` listener on GroupMealPlan raising on the second insert, a replace of two entries onto target meals of the same type answers >= 400 and GET (include_week_entries=true) returns the same entries with the same ids and positions; the number of GroupMealPlanCopy rows is unchanged",
        "the same holds when the listener is on GroupMealPlanCopy and raises on the record insert"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct]
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-09 [behavior]: One notification for the whole copy

{
  "expectation": "A successful copy that creates entries sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification'",
      "asserts": [
        "monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of the caller and the plural English message",
        "then copies an empty range (mode replace onto occupied days) and repeats a fully skipped copy, and asserts no further calls. A single-entry copy gives the singular message."
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-EVENT [direct]
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-10 [behavior]: Undo removes the entries the copy created

{
  "expectation": "An undo of a copy deletes every unchanged entry that the copy created, in day and week lists, and answers 200. All other entries of the plan stay, including the source entries and entries added after the copy.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_removes_copies'",
      "asserts": [
        "after an append of day and week entries, undo with the copy's `copyId` removes exactly the created entries and lists their ids; an entry added to a target day after the copy stays",
        "a copy that created nothing is undone with 200 and both lists empty",
        "with EventBusService.dispatch recorded, the undo makes no call"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-EVENT [direct], DM-MPCOPY [direct], DEC-MPCOPY-UNDO-MATCH [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-01
Within: MPCOPY

# MPCOPY-11 [behavior]: Undo keeps copied entries that someone changed

{
  "expectation": "An entry that the copy created and that someone has changed since stays as it is when the copy is undone; the other entries of the copy are still removed.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_keeps_changed'",
      "asserts": [
        "a copy edited by title via PUT, one edited by recipe scale and one moved to another day by reorder all stay, with their new values",
        "a copy only reordered within its day, and one shifted by a later entry added before it, are removed",
        "a copy that was deleted by hand does not make the undo fail",
        "an entry that got the id of a deleted copy (created_at differs) is not deleted"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct], DEC-MPCOPY-UNDO-MATCH [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-10, MPCOPY-01 (2 hops)
Within: MPCOPY

# MPCOPY-12 [behavior]: Undo brings back what replace removed

{
  "expectation": "An undo of a replace copy brings back the entries replace removed, with all their content and at their former place in their day or week list, also entries of other household members.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_restores_replaced'",
      "asserts": [
        "after replacing a dinner that sat between breakfast and dessert, and a week entry, undo gives the former order and for each restored entry the former id, date, endDate, entryType, title, text, recipeId, recipeScale, userId (another member's stays theirs), createdAt and updatedAt",
        "two removed neighbours come back in their former order",
        "when an entry was added to the list after the copy, the restored entry still follows its former predecessor and positions in that list are distinct",
        "it comes back also when the replacing copy was changed and therefore stays",
        "an entry whose recipe was deleted, and one whose owner was deleted, are not restored while the rest is, with status 200",
        "replace copy A, then a replace copy B that removes A's entries, then undo B and then A: the plan is as before A",
        "a removed entry whose id is taken by a newer entry is restored under another id and the newer entry is untouched"
      ]
    }
  ],
  "constraints": [
    "Positions are numbers only for ordering: after an undo they need not equal the old numbers."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DEC-MPCOPY-EVENT [direct], DM-MPCOPY [direct], DEC-MPCOPY-UNDO-RESTORE [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-03, MPCOPY-10, MPCOPY-01 (2 hops)
Within: MPCOPY

# MPCOPY-13 [behavior]: Only the maker can undo a copy

{
  "expectation": "An undo succeeds only for the person who made the copy. Another member of that household gets 403; anyone outside the household, and any unknown copy id, gets 404. A refused undo changes nothing.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_permissions'",
      "asserts": [
        "another member of the household gets 403, also one allowed to manage the household",
        "h2_user (same group), a user of another group, a random UUID and the string 'abc' get 404",
        "a maker who has moved to another household gets 404",
        "the plan is unchanged after each refusal and the maker can still undo (before moving)"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct], DEC-MPCOPY-UNDO-STATUS [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-10, MPCOPY-01 (2 hops)
Within: MPCOPY

# MPCOPY-14 [behavior]: A copy can be undone only once

{
  "expectation": "A second undo of the same copy answers 409 and changes nothing, also when both requests run at the same time.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_only_once'",
      "asserts": [
        "the second request answers 409 and does not remove or restore anything, also for a replace copy",
        "it answers 409 also when the copy is by then older than 24 hours",
        "when the record is marked undone by another session after it was read but before the undo marks it, the request answers 409 and changes nothing"
      ]
    }
  ],
  "constraints": [
    "Mark the record with one conditional UPDATE (SET undone_at WHERE id = ... AND undone_at IS NULL) inside the undo's transaction and answer 409 when it changes no row."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct], DEC-MPCOPY-UNDO-STATUS [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-10, MPCOPY-01 (2 hops)
Within: MPCOPY

# MPCOPY-15 [behavior]: A copy can be undone for 24 hours

{
  "expectation": "An undo more than 24 hours after the copy answers 410 and changes nothing; up to 24 hours it works.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_expires'",
      "asserts": [
        "with the record's created_at set back 24 hours and 1 minute the undo answers 410 and the plan is unchanged",
        "with created_at set back 23 hours and 59 minutes it answers 200"
      ]
    }
  ],
  "constraints": [
    "Compare in UTC with the record's created_at."
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct], DEC-MPCOPY-UNDO-STATUS [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-10, MPCOPY-01 (2 hops)
Within: MPCOPY

# MPCOPY-16 [behavior]: A failed undo changes nothing

{
  "expectation": "If any write fails during an undo, the request answers with an error status, the plan is exactly as before the request, and the copy can still be undone.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_is_atomic'",
      "asserts": [
        "with a `before_insert` listener on GroupMealPlan raising during the restore of a replace copy, status >= 400 and GET returns the same ids and positions as before the undo",
        "after removing the listener, undo of the same copyId answers 200"
      ]
    }
  ]
}

Rules: DOM-MEALPLAN [inherited], POL-MPCOPY [inherited], DEC-MPCOPY-TX [inherited], DM-MPCOPY [direct]
Implements: API-MPCOPY-UNDO, DOM-MEALPLAN (2 hops)
Depends on: MPCOPY-12, MPCOPY-03 (2 hops), MPCOPY-10 (2 hops), MPCOPY-01 (3 hops)
Within: MPCOPY

# Referenced nodes: rules and contracts are binding, dependencies are what you can rely on

## DOM-MEALPLAN [domain]: Existing meal plan entries: day lists, week lists, positions, ownership

{
  "statement": "A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py"
  ],
  "constraints": [
    "position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.",
    "A user can set any order by hand (PUT /households/mealplans/reorder), for example dinner before breakfast. Only position carries that order.",
    "RepositoryMeals.create places an entry by entry_type and commits. RepositoryGeneric create, create_many and delete_many also commit, and create_many does not compute positions.",
    "The session uses autoflush=False: a query does not see objects that are added but not flushed.",
    "Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py.",
    "id is an integer that SQLite can hand out again after the newest row was deleted. id together with created_at identifies one entry over time.",
    "Deleting a recipe or a user deletes their meal plan entries (ORM cascade). A user who moves to another household takes their entries along."
  ]
}

## POL-MPCOPY [policy]: Copy stays inside the existing meal plan conventions

{
  "statement": "The copy and undo feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. Copy and undo read, add, change and remove entries of the caller's household only, including in a group with several households.",
  "severity": "hard",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service",
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped' passes. The implementer adds this test; it goes through the HTTP API and gives a second household of the same group (fixture h2_user) entries on source and target days, copies with mode replace as unique_user, then asserts that h2_user's entries are unchanged and that none of them appear in `created`."
  ],
  "constraints": [
    "Backend only. Do not add frontend UI. Add translation strings to mealie/lang/messages/en-US.json only.",
    "The only database change is the new copy record table (DM-MPCOPY). GroupMealPlan gets no new column.",
    "Any authenticated household member can copy, as for POST /households/mealplans. Who can undo is stated by MPCOPY-13.",
    "Do not edit generated files by hand. After schema or route changes run `PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes`. The schema generator also reorders other mealie/schema/*/__init__.py files: keep only the change in mealie/schema/meal_plan/__init__.py (git checkout the others). The routes generator updates tests/utils/api_routes/__init__.py.",
    "Run the TypeScript type generator (`... main.py types`) only if the frontend dependencies are installed. If they are not, leave frontend/app/lib/api/types/ unchanged and say so in the commit message."
  ]
}

## DEC-MPCOPY-TX [decision]: Copy and undo: one snapshot, one transaction, ORM writes

{
  "statement": "RepositoryMeals methods do the whole copy and the whole undo, as reorder does. A copy first reads all source and target entries as they are before any change, then adds the copies with session.add of GroupMealPlan objects, removes entries with session.delete, computes positions itself, adds the GroupMealPlanCopy record and calls session.commit exactly once. An undo does its removals, restores, position changes and the marking of the record in the same way with exactly one commit. On any exception they call session.rollback and raise again.",
  "category": "pattern",
  "verification": [
    "Review: the copy path and the undo path each have exactly one commit and call none of repo.create, create_many, delete, delete_many; they use no bulk insert() or bulk delete() of meal plan entries. The tests of MPCOPY-08 and MPCOPY-16 check the outcome."
  ],
  "metadata": {
    "rationale": "RepositoryMeals.create, create_many and delete_many commit on their own, so a failure halfway leaves a partly changed plan. create also places entries by meal type, which loses a hand-arranged order. Reading first makes overlapping source and target ranges copy the old plan."
  },
  "constraints": [
    "The controller maps an unexpected failure of either route with self.mixins.handle_exception (error status 400, or 409 for an integrity error), as the other meal plan routes do. The undo's own 403/404/409/410 must not be turned into these."
  ]
}

## API-MPCOPY [api_contract]: POST /api/households/mealplans/copy

{
  "statement": "Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): copyId (UUID, names this copy for undo; present on every successful copy, also one that creates nothing), created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skipped (list[PlanEntrySkipped], a new MealieOutModel with date (date) and entryType (PlanEntryType): the meals that mode skip left out). The old field skippedDays is removed, not kept alongside.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract'",
      "asserts": [
        "omitting `mode` gives status 201 and exactly the response keys `copyId` (a UUID), `created` and `skipped` (empty list); there is no `skippedDays`",
        "each created item equals the item GET /households/mealplans/{id} returns",
        "`created` is in the documented order for a day with two entries, the next day and a week entry starting on the first day",
        "a copy of an empty range returns 201 with `created` and `skipped` empty and a `copyId` different from the earlier one",
        "an unknown mode returns 422"
      ]
    }
  ],
  "constraints": [
    "All schemas live in mealie/schema/meal_plan/new_meal.py. Python names are snake_case (copy_id, start_date, target_start_date, entry_type); MealieModel provides the camelCase aliases.",
    "`created` is ordered by date, then day entries before week entries, then position.",
    "`skipped` is ordered by date, then by the declaration order of PlanEntryType (breakfast, lunch, dinner, side, snack, drink, dessert), and holds each (date, entryType) at most once, also when both the day meal and the week meal of that type on that date were left out.",
    "A request that copies nothing is not an error: 201 with an empty `created`."
  ]
}

## DEC-MPCOPY-MEALS [decision]: Meals are compared by date, list and type

{
  "statement": "A meal is (date, day list or week list, entry_type). skip and replace compare a source entry's meal on its target date with the household's entries of the same meal. replace removes only meals that receive at least one copy; a target day or meal that receives nothing is left alone. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days. In every mode copies are placed after the entries that stay.",
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-02 to MPCOPY-05 and MPCOPY-07."
  ],
  "metadata": {
    "rationale": "The request makes the meal type decide and says whole-week entries are compared only with whole-week entries starting on the same day. Placing copies after what stays is the spec author's reading of 'order within the day stays': a replaced breakfast can therefore end up after a dinner that stayed.",
    "rejected_alternatives": [
      {
        "title": "Put replacing copies where the replaced meal was",
        "reason": "It changes the existing rule for order, which the request says stays, and needs a merge rule for several meals."
      },
      {
        "title": "A week entry makes its start day occupied",
        "reason": "A week entry is not planned for a day, and the request compares week entries only with week entries."
      }
    ]
  }
}

## DM-MPCOPY [data_model]: Copy record: table group_meal_plan_copies

{
  "statement": "New model GroupMealPlanCopy (mealie/db/models/household/mealplan.py, exported like the other household models), table group_meal_plan_copies: id (GUID primary key, default GUID.generate; this is the copyId), group_id, household_id, user_id (GUID, not null, the maker; no foreign keys), created_at (from SqlAlchemyBase, the time of the copy), undone_at (NaiveDateTime, null until undone), snapshot (Text, not null: a JSON document serialised by the application). The snapshot holds, for every entry the copy created, id, created_at, date, end_date, entry_type, title, text, recipe_id, recipe_scale, user_id, group_id as written; and for every entry replace removed, the same fields plus update_at and the (id, created_at) of the entries that preceded it in its list before the copy, in list order. An Alembic migration with down_revision a136609cde0f (or the then newest head) creates the table on SQLite and PostgreSQL. Every successful copy stores one record; records are never deleted.",
  "verification": [
    {
      "command": "uv run --frozen pytest tests/unit_tests/test_alembic.py tests/unit_tests/services_tests/backup_v2_tests",
      "asserts": [
        "the migrations form one chain",
        "every NaiveDateTime column, undone_at included, is restored from a backup as a datetime"
      ]
    },
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_record_survives_backup_conversion'",
      "asserts": [
        "a record row of a replacing copy, JSON-encoded as AlchemyExporter.dump does and passed through AlchemyExporter.convert_types, keeps `snapshot` as the identical string"
      ]
    }
  ],
  "constraints": [
    "`snapshot` must not be a SQLAlchemy JSON column: AlchemyExporter.convert_types (mealie/services/backups_v2/alchemy_exporter.py) rewrites nested dicts and lists and breaks the row on restore.",
    "Add `undone_at` to AlchemyExporter.look_for_datetime.",
    "No foreign keys, so that deleting a user, household or group is not blocked by old records."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Undo works for 24 hours, across restarts and several workers, so the state is in the database. Records are kept so that an old copyId answers 410 and a used one 409, not 404."
  }
}

## DEC-MPCOPY-EVENT [decision]: One bulk created event for a whole copy, none for an undo

{
  "statement": "A copy that creates at least one entry publishes exactly one event of the existing type EventTypes.mealplan_entry_created, after the commit, with document_data EventMealplanBulkData (new class in event_types.py: document_type mealplan, operation create, mealplan_ids list[int] of the new entries, date = targetStartDate, end_date = last target day). The message is translation key notifications.mealplan-entries-copied, en-US value: \"{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}\". An undo publishes no event at all, neither for the entries it removes nor for those it brings back.",
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-09 and MPCOPY-10."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Reusing the created event type reaches the existing subscribers without a new notifier option or a migration. A separate data class follows the other bulk events, since EventMealplanData describes one entry. Passing count to the translator selects the singular or plural form. The request names no notification for undo; entries removed by replace are already silent, and announcing an undo would need new message strings.",
    "rejected_alternatives": [
      {
        "title": "New event type for copies",
        "reason": "It needs a new notifier option and a migration, and existing subscribers would get nothing."
      }
    ]
  },
  "constraints": [
    "Do not publish mealplan_entry_deleted or any per-entry event for entries that replace removes. A copy that creates nothing publishes nothing, even if replace removed entries."
  ]
}

## DEC-MPCOPY-UNDO-MATCH [decision]: What counts as a copied entry that someone changed

{
  "statement": "An undo deletes an entry only if it is one the copy created (same id and created_at as recorded) and its date, end_date, entry_type, title, text, recipe_id, recipe_scale, user_id and group_id all equal what the copy wrote. A difference in position alone, or in update_at, is not a change. An entry edited and then set back to the recorded values counts as unchanged. An entry that no longer exists is ignored.",
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-10 and MPCOPY-11."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Positions are renumbered whenever another entry is added to the same list, so position or update_at would mark entries as changed that nobody touched. Moving an entry to another day or between day and week does change date or end_date.",
    "rejected_alternatives": [
      {
        "title": "Compare update_at",
        "reason": "Adding or reordering other entries rewrites it, so undo would leave untouched copies behind."
      },
      {
        "title": "A reorder within the day counts as a change",
        "reason": "It cannot be told apart from the renumbering done when another entry is added."
      }
    ]
  }
}

## API-MPCOPY-UNDO [api_contract]: POST /api/households/mealplans/copy/{copyId}/undo

{
  "statement": "Route on the existing meal plan router (GroupMealplanController), path /copy/{copy_id}/undo, no request body. Response 200, PlanEntryCopyUndoOut (MealieOutModel, in mealie/schema/meal_plan/new_meal.py): removed (list[int], ids of the entries the undo deleted, ascending) and restored (list[PlanEntryOut], the entries brought back, as GET returns them, ordered by date, day entries before week entries, then position). Both can be empty.",
  "verification": [
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_removes_copies'",
      "asserts": [
        "status 200 with exactly the keys `removed` and `restored`",
        "`removed` lists the deleted ids ascending"
      ]
    },
    {
      "command": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_undo_restores_replaced'",
      "asserts": [
        "each item of `restored` equals what GET /households/mealplans/{id} returns, in the documented order"
      ]
    }
  ],
  "constraints": [
    "The request names only the status; the response body was chosen by the spec author so that a client sees what happened.",
    "Errors are 403, 404, 409 and 410 as DEC-MPCOPY-UNDO-STATUS states."
  ]
}

## DEC-MPCOPY-UNDO-RESTORE [decision]: How replaced entries come back

{
  "statement": "Every entry replace removed is brought back, also when a changed copy or a newer entry now holds the same meal. It keeps its date, end_date, entry_type, title, text, recipe_id, recipe_scale, user_id, group_id, created_at and update_at, and its old id if no entry has that id now (otherwise it gets a new one). It is not brought back if its recipe no longer exists, or its owner no longer exists or is no longer in the copy's household; the undo still succeeds. Place: in its list (date, day or week), entries are inserted in their former order, each directly after the nearest of its recorded predecessors that is now in that list (matched by id and created_at), or first if there is none; then the list is numbered 0..n-1. Undos of several copies each reverse only their own record against the plan as it is then, in whatever order they are made.",
  "category": "interface",
  "verification": [
    "Covered by the test of MPCOPY-12."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Without later changes this gives exactly the former order, and it stays well defined after others add or reorder entries. An entry whose recipe or owner is gone would have been deleted or moved with them had replace not removed it. Keeping the id and created_at lets an earlier copy's undo still recognise an entry that a later copy removed and its undo brought back. One consequence is accepted: undoing a later replace can bring back entries of an earlier copy that was already undone.",
    "rejected_alternatives": [
      {
        "title": "Restore the old position numbers",
        "reason": "Numbers are shifted by later additions and reorders, so they can collide or land in the wrong place."
      },
      {
        "title": "Restore with new ids always",
        "reason": "An earlier copy could no longer recognise its own entries, and clients lose their references."
      },
      {
        "title": "Restore an entry without its deleted recipe",
        "reason": "An entry with neither recipe nor title is invalid and breaks reading the plan."
      }
    ]
  }
}

## DEC-MPCOPY-UNDO-STATUS [decision]: Who gets which status from undo

{
  "statement": "Checks in this order, the first that applies answers: 404 if copy_id is not a UUID, names no record, or the record's household is not the caller's current household (also for the maker after moving, and for admins of other households or groups); 403 if the caller is not the maker; 409 if the record is already undone; 410 if now - created_at is more than 24 hours. A refused request changes nothing. 404 bodies do not differ between an unknown id and another household's.",
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-13 to MPCOPY-15."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. The request gives the statuses but not their precedence. Household first hides other households' copies; maker before state tells others nothing about it; a used copy stays 'already undone' after it has expired. Permissions such as household management do not let another member undo.",
    "rejected_alternatives": [
      {
        "title": "410 before 409",
        "reason": "A client repeating an undo a day later would be told it expired although it had succeeded."
      },
      {
        "title": "422 for a malformed id",
        "reason": "The request says unknown ids answer 404, and a malformed one is unknown."
      }
    ]
  },
  "constraints": [
    "Declare copy_id as str in the route and parse it, so that FastAPI does not answer 422. Use not_found() and forbidden() of mealie/routes/_base/permissions.py for 404 and 403."
  ]
}


