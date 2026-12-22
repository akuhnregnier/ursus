You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U2: One notification for the whole copy):

# DOM-MEALPLAN [domain]: Existing meal plan entries: day lists, week lists, positions, ownership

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
    "Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py."
  ]
}

## Effective constraints (8)
- own: position values in a list can have gaps (delete does not renumber). Do not assume 0..n-1.
- own: A user can set any order by hand (PUT /households/mealplans/reorder), for example dinner before breakfast. Only position carries that order.
- own: RepositoryMeals.create places an entry by entry_type and commits. RepositoryGeneric create, create_many and delete_many also commit, and create_many does not compute positions.
- own: The session uses autoflush=False: a query does not see objects that are added but not flushed.
- own: Code: mealie/db/models/household/mealplan.py, mealie/repos/repository_meals.py, mealie/schema/meal_plan/new_meal.py, mealie/routes/households/controller_mealplan.py.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# POL-MPCOPY [policy]: Copy stays inside the existing meal plan conventions

{
  "statement": "The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.",
  "severity": "hard",
  "verification": [
    "uv run --frozen pytest tests/integration_tests/user_household_tests/test_group_mealplan.py tests/unit_tests/services_tests/event_bus_service",
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_household_scoped' passes. The implementer adds this test; it goes through the HTTP API and gives a second household of the same group (fixture h2_user) entries on source and target days, copies with mode replace as unique_user, then asserts that h2_user's entries are unchanged and that none of them appear in `created`."
  ],
  "constraints": [
    "Backend only. Do not add frontend UI. Add translation strings to mealie/lang/messages/en-US.json only.",
    "No database migration and no new model column is necessary.",
    "Any authenticated household member can copy, as for POST /households/mealplans.",
    "Do not edit generated files by hand. After schema or route changes run `PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes`. The schema generator also reorders other mealie/schema/*/__init__.py files: keep only the change in mealie/schema/meal_plan/__init__.py (git checkout the others). The routes generator updates tests/utils/api_routes/__init__.py.",
    "Run the TypeScript type generator (`... main.py types`) only if the frontend dependencies are installed. If they are not, leave frontend/app/lib/api/types/ unchanged and say so in the commit message."
  ]
}

## Effective constraints (8)
- own: Backend only. Do not add frontend UI. Add translation strings to mealie/lang/messages/en-US.json only.
- own: No database migration and no new model column is necessary.
- own: Any authenticated household member can copy, as for POST /households/mealplans.
- own: Do not edit generated files by hand. After schema or route changes run `PRODUCTION=true uv run --frozen python dev/code-generation/main.py schema routes`. The schema generator also reorders other mealie/schema/*/__init__.py files: keep only the change in mealie/schema/meal_plan/__init__.py (git checkout the others). The routes generator updates tests/utils/api_routes/__init__.py.
- own: Run the TypeScript type generator (`... main.py types`) only if the frontend dependencies are installed. If they are not, leave frontend/app/lib/api/types/ unchanged and say so in the commit message.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# API-MPCOPY [api_contract]: POST /api/households/mealplans/copy

{
  "statement": "Route on the existing meal plan router (GroupMealplanController). Request body PlanEntryCopyCreate (MealieModel): startDate (date, required), endDate (date, required; both days included), targetStartDate (date, required), mode (PlanEntryCopyMode: append | replace | skip; default append). Response 201, PlanEntryCopyOut (MealieOutModel): created (list[PlanEntryOut], the new entries, the same shape as GET returns, including recipe) and skippedDays (list[date]).",
  "verification": [
    "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_contract' passes. The implementer adds this test; it goes through the HTTP API and omits `mode`, asserts status 201, the response keys `created` and `skippedDays` (empty list), that each created item equals the item GET /households/mealplans/{id} returns, and that an unknown mode returns 422. It also copies a day with two entries, the next day and a week entry that starts on the first day, and asserts the documented order of `created`; a copy of an empty range returns 201 with `created` empty."
  ],
  "constraints": [
    "Both schemas live in mealie/schema/meal_plan/new_meal.py. Python names are snake_case (start_date, target_start_date, skipped_days); MealieModel provides the camelCase aliases.",
    "`created` is ordered by date, then day entries before week entries, then position.",
    "A request that copies nothing is not an error: 201 with an empty `created`."
  ]
}

## Effective constraints (6)
- own: Both schemas live in mealie/schema/meal_plan/new_meal.py. Python names are snake_case (start_date, target_start_date, skipped_days); MealieModel provides the camelCase aliases.
- own: `created` is ordered by date, then day entries before week entries, then position.
- own: A request that copies nothing is not an error: 201 with an empty `created`.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# DEC-MPCOPY-EVENT [decision]: One bulk created event for a whole copy

{
  "statement": "A copy that creates at least one entry publishes exactly one event of the existing type EventTypes.mealplan_entry_created, after the commit, with document_data EventMealplanBulkData (new class in event_types.py: document_type mealplan, operation create, mealplan_ids list[int] of the new entries, date = targetStartDate, end_date = last target day). The message is translation key notifications.mealplan-entries-copied, en-US value: \"{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}\".",
  "category": "interface",
  "verification": [
    "Covered by the test of MPCOPY-09."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. Reusing the created event type reaches the existing subscribers without a new notifier option or a migration. A separate data class follows the other bulk events, since EventMealplanData describes one entry. Passing count to the translator selects the singular or plural form.",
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

## Effective constraints (4)
- own: Do not publish mealplan_entry_deleted or any per-entry event for entries that replace removes. A copy that creates nothing publishes nothing, even if replace removed entries.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# MPCOPY-09 [behavior]: One notification for the whole copy

{
  "expectation": "A successful copy that creates entries sends one new-meal-plan-entry notification for the whole copy. A copy that creates nothing, or that fails, sends none.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_sends_one_notification' passes. The implementer adds this test; it goes through the HTTP API and monkeypatches EventBusService.dispatch to record calls, copies three entries with mode replace onto occupied days and asserts exactly one call, with event_type mealplan_entry_created, mealplan_ids equal to the created ids, the household id of the caller and the plural English message; then copies an empty range (mode replace onto occupied days) and repeats a fully skipped copy, and asserts no further calls. A single-entry copy gives the singular message."
}

## Effective constraints (4)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.
- DEC-MPCOPY-EVENT (One bulk created event for a whole copy) [direct]: A copy that creates at least one entry publishes exactly one event of the existing type EventTypes.mealplan_entry_created, after the commit, with document_data EventMealplanBulkData (new class in event_types.py: document_type mealplan, operation create, mealplan_ids list[int] of the new entries, date = targetStartDate, end_date = last target day). The message is translation key notifications.mealplan-entries-copied, en-US value: "{count} meal plan entry copied for {date} to {end_date} | {count} meal plan entries copied for {date} to {end_date}".

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.

