You are a developer on the repository in the current directory. Implement the unit below. The project is specified as a spec graph in `specgraph/`, handled with the `ursus` CLI (on your PATH). Work the way the project requires: follow `.claude/skills/ursus-implement/SKILL.md` (and `ursus-author` when you change the graph); their docs are in /opt/ursus/docs. The brief below is the `ursus context` output for this unit's nodes; you may query and edit the graph as the skills say. Nobody can answer questions. Earlier units of the same project may already be committed.

Rules:
- Implement what the spec says, with tests. Follow the repository's own conventions.
- Whenever the spec leaves you without something you need, contradicts itself or the code, write it down when it happens in `/work/handoff/worklog.md`: which node, what was missing or wrong, where you got it from in the end (code, elsewhere in the graph, own assumption, nowhere), and what you did. Then make the most sensible choice and go on. Log it there too when a tool, its docs or the format gets in your way: what you tried, what happened, what you wanted instead, and how much it mattered (minor, major, blocker). Only things that really happened; an empty log is fine.
- Work only inside this directory, apart from reading the docs.
- Run the relevant tests and the repository's own lint and type checks. Commit everything as one commit.

Workstation: Python dependencies are installed (`uv run --frozen ...`), tests use SQLite. `mise` and Docker are not available: run the commands behind the `mise` tasks directly. Frontend dependencies are not installed. The full test suite is slow; run the parts that matter, at most 3 workers.

End with a short summary: what you built, which checks you ran with their results, which nodes you changed, and which parts of the spec you did not follow and why.

THE BRIEF (U1: Copy endpoint: shift, order, modes, week entries, validation, overlap, atomicity):

# MPCOPY [feature]: Copy a stretch of the meal plan

{
  "description": "A household copies the days startDate..endDate of its own meal plan so that the first day lands on targetStartDate. Backend only: POST /api/households/mealplans/copy. No frontend UI."
}

## Effective constraints (3)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [direct]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [direct]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [direct]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (0)

## Depends on, transitive (0)


---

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

# DEC-MPCOPY-TX [decision]: One snapshot, one transaction, ORM inserts

{
  "statement": "A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.",
  "category": "pattern",
  "verification": [
    "Review: the copy path has exactly one commit and calls none of repo.create, create_many, delete, delete_many; it uses no bulk insert() statement."
  ],
  "metadata": {
    "rationale": "RepositoryMeals.create, create_many and delete_many commit on their own, so a failure halfway leaves a partly changed plan. create also places entries by meal type, which loses a hand-arranged order. Reading first makes overlapping source and target ranges copy the old plan."
  },
  "constraints": [
    "The controller maps a failure with self.mixins.handle_exception (error status 400, or 409 for an integrity error), as the other meal plan routes do."
  ]
}

## Effective constraints (4)
- own: The controller maps a failure with self.mixins.handle_exception (error status 400, or 409 for an integrity error), as the other meal plan routes do.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# DEC-MPCOPY-SLOTS [decision]: Which target entries each mode looks at

{
  "statement": "The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.",
  "category": "interface",
  "verification": [
    "Covered by the tests of MPCOPY-03, MPCOPY-04 and MPCOPY-05."
  ],
  "metadata": {
    "rationale": "Not settled by the request; decided by the spec author. A week entry is not planned for a day, so it does not make a day occupied. Selection by start date is the same for source and target, so a repeated replace or skip does not pile up week entries.",
    "rejected_alternatives": [
      {
        "title": "A week entry makes its start day occupied",
        "reason": "One weekly note would block the day meals of that date in skip mode."
      },
      {
        "title": "replace clears only days that receive copies",
        "reason": "The request says that what is on the target days is removed first."
      }
    ]
  }
}

## Effective constraints (3)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# MPCOPY-01 [behavior]: Copy shifts every entry and keeps its content

{
  "expectation": "A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_shifts_and_copies_all_fields' passes. The implementer adds this test; it goes through the HTTP API and creates entries (one with a recipe and recipeScale 2.5, one with title and text) on the first and last source day, one entry the day before and one the day after the range, and one entry made by a second user of the same household; it copies with a target in another month and asserts exactly the in-range entries are created with the shifted dates, all listed fields, and userId = the caller.",
  "constraints": [
    "targetStartDate can be earlier or later than startDate, in the past or future.",
    "A recipe from another household of the group is copied as it is; do not validate or drop it."
  ]
}

## Effective constraints (5)
- own: targetStartDate can be earlier or later than startDate, in the past or future.
- own: A recipe from another household of the group is copied as it is; do not validate or drop it.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (0)


---

# MPCOPY-02 [behavior]: Copies keep day order and append after existing entries

{
  "expectation": "Copies of one list keep the relative order (position, then id) of their source list, also when it was arranged by hand. In append mode they come after every entry already in the target list, whatever its meal type, and the existing entries keep their positions.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_keeps_manual_order' passes. The implementer adds this test; it goes through the HTTP API and reorders a source day so that dinner comes before breakfast, puts entries (one of a later meal type such as dessert) on the target day, copies with append and asserts that GET returns the existing entries first in their old order and then the copies in the hand-arranged source order.",
  "constraints": [
    "Do not place copies by meal type. New positions start at (highest existing position in that list) + 1, or 0 in an empty list."
  ]
}

## Effective constraints (4)
- own: Do not place copies by meal type. New positions start at (highest existing position in that list) + 1, or 0 in an empty list.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.


---

# MPCOPY-03 [behavior]: Mode replace clears the target days first

{
  "expectation": "With mode replace, the household's day entries and week entries dated on any target day are removed, then the copies are added. Entries outside the target days stay. The removal also happens when there is nothing to copy. skippedDays is empty.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_replace' passes. The implementer adds this test; it goes through the HTTP API and copies a two-day range whose second source day is empty onto target days that both have day entries, with a week entry starting on a target day, a week entry starting one day before targetStartDate and an entry after the last target day; it asserts that only the copy is on the target days, the two outside entries remain, and skippedDays is empty."
}

## Effective constraints (4)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.
- DEC-MPCOPY-SLOTS (Which target entries each mode looks at) [direct]: The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.


---

# MPCOPY-04 [behavior]: Mode skip leaves occupied target days alone

{
  "expectation": "With mode skip, a target date that already has a day entry of the household gets no day entries, keeps its entries unchanged and appears in skippedDays. Every other target date gets its copies. skippedDays lists every occupied target date, also when its source day is empty, sorted ascending without duplicates.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_skip' passes. The implementer adds this test; it goes through the HTTP API and uses a three-day range where target day 1 is occupied and has source entries, day 2 is free and has source entries, day 3 is occupied and its source day is empty, and asserts the created entries, the untouched target entries and skippedDays == [day1, day3].",
  "constraints": [
    "A week entry on a target date does not make that date occupied for day entries."
  ]
}

## Effective constraints (5)
- own: A week entry on a target date does not make that date occupied for day entries.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.
- DEC-MPCOPY-SLOTS (Which target entries each mode looks at) [direct]: The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.


---

# MPCOPY-05 [behavior]: Week entries are copied as week entries

{
  "expectation": "A week entry whose start date (date) is within startDate..endDate is copied as a week entry, with date and end_date both shifted, also when its week ends after endDate. A week entry that starts before startDate is not copied, even if it overlaps the range. Append and position order apply to the week list of a date separately from its day list. In skip mode, a target date that already has a week entry gets no week entries.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_week_entries' passes. The implementer adds this test; it goes through the HTTP API and has a week entry starting on the last source day and one starting the day before startDate, and asserts that only the first is created, with endDate = its new date + 6 days. It also asserts that with mode skip a target date holding only a week entry still receives day entries and is not in skippedDays, but receives no week entry, and that a target date holding only a day entry still receives the week entry while its date is in skippedDays."
}

## Effective constraints (4)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.
- DEC-MPCOPY-SLOTS (Which target entries each mode looks at) [direct]: The target days are targetStartDate through targetStartDate + (endDate - startDate), all of them, also days whose source day is empty. replace removes, on every target day, the day entries and the week entries that start on that day. skip treats day lists and week lists separately: a target date with a day entry gets no day entries and is listed in skippedDays; a target date that already has a week entry starting on it gets no week entries and is not listed for that reason. Week entries that start before targetStartDate are never touched, even if their week overlaps the target days.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.


---

# MPCOPY-06 [behavior]: Invalid copy ranges are rejected

{
  "expectation": "The request answers 422 and changes nothing when endDate is before startDate, when the range holds more than 31 days (endDate - startDate > 30 days), or when targetStartDate + (endDate - startDate) + 6 days is after date.max (9999-12-31). A range of one day and a range of exactly 31 days are accepted.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_range_validation' passes. The implementer adds this test; it goes through the HTTP API and asserts 422 for endDate one day before startDate, for a 32-day range and for targetStartDate 9999-12-31, and 201 for a 1-day and a 31-day range.",
  "constraints": [
    "Validate in PlanEntryCopyCreate with pydantic validators, so that FastAPI answers 422."
  ]
}

## Effective constraints (4)
- own: Validate in PlanEntryCopyCreate with pydantic validators, so that FastAPI answers 422.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.


---

# MPCOPY-07 [behavior]: Overlapping ranges copy the plan as it was before

{
  "expectation": "When source and target days overlap, what is copied is exactly the source content from before the request, in every mode: no copy is copied again, and replace copies an entry even when that entry is itself on a target day and gets removed. In skip mode, occupancy is judged on the plan from before the request.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_overlapping_ranges' passes. The implementer adds this test; it goes through the HTTP API and has distinct titles on days 1, 2, 3 and copies days 1-3 onto day 2. With replace it asserts days 1..4 hold [t1], [t1], [t2], [t3]; with append (fresh dates) [t1], [t2, t1], [t3, t2], [t3]; with skip (fresh dates) only day 4 gets t3 and skippedDays is days 2 and 3.",
  "constraints": [
    "targetStartDate equal to startDate is valid: append duplicates, replace recreates the entries (the caller becomes their owner), skip skips the occupied days."
  ]
}

## Effective constraints (4)
- own: targetStartDate equal to startDate is valid: append duplicates, replace recreates the entries (the caller becomes their owner), skip skips the occupied days.
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.


---

# MPCOPY-08 [behavior]: A failed copy changes nothing

{
  "expectation": "If any write fails during a copy, the request answers with an error status and the household's plan is exactly as before: no copy exists and no entry that replace removes is gone.",
  "verification": "uv run --frozen pytest 'tests/integration_tests/user_household_tests/test_group_mealplan_copy.py::test_copy_mealplan_is_atomic' passes. The implementer adds this test; it goes through the HTTP API and registers a SQLAlchemy `before_insert` listener on GroupMealPlan that raises on the second insert (removed again after the request), copies two entries with mode replace onto occupied target days, and asserts status >= 400 and that GET (include_week_entries=true) returns the same entries with the same ids and positions as before."
}

## Effective constraints (3)
- DOM-MEALPLAN (Existing meal plan entries: day lists, week lists, positions, ownership) [inherited]: A meal plan entry (GroupMealPlan, table group_meal_plans) has date, end_date, position, entry_type, title, text, recipe_id, recipe_scale, group_id, user_id. end_date NULL means a day entry. end_date = date + 6 days (WEEK_ENTRY_LENGTH) means a week entry, which is planned for that week and not for a day. The day entries of a date and the week entries that start on that date are two separate lists. Each list has its own order: position ascending, then id. A household's entries are those whose user belongs to it (household_id is a proxy through user_id).
- POL-MPCOPY (Copy stays inside the existing meal plan conventions) [inherited]: The copy feature adds behaviour only. The create, read, update, delete, reorder, random, today, iCal and webhook behaviour of the meal plan does not change. The copy reads, adds and removes entries of the caller's household only, including in a group with several households.
- DEC-MPCOPY-TX (One snapshot, one transaction, ORM inserts) [inherited]: A RepositoryMeals method does the whole copy, as reorder does. It first reads all source entries (and the target entries it needs) as they are before any change. It then adds the copies with session.add of GroupMealPlan objects and removes entries with session.delete, computes positions itself, and calls session.commit exactly once. On any exception it calls session.rollback and raises again.

## Contained in (1)
- MPCOPY (Copy a stretch of the meal plan) [1 hop(s)]

## Depends on, transitive (1)
- MPCOPY-01 (Copy shifts every entry and keeps its content) [1 hop(s)]: A copy creates one new entry for each day entry of the caller's household dated startDate through endDate (both included). Each copy is dated source date + (targetStartDate - startDate), and has the same entry_type, recipe_id, title, text and recipe_scale. Its user_id is the caller, its group_id and householdId are the caller's. Source entries stay unchanged in append mode.

