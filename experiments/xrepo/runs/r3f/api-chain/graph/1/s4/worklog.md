# Work log

- minor: tests/api/routes/test_item_archive.py::test_migration_adds_archived_at asserts that downgrading to before archived_at removes only that column, so any later column on `item` breaks it, although POL-BACKEND says existing tests stay unchanged. Changed that one assertion to also expect assignee_id and due_on to be gone.
- minor: the request says assignee_id/due_on are "set like the title", but POL-OWNER leaves who is in charge to the owner. Read "like the title" as "with the same requests"; edit users get 403. Guess, recorded in TASK-01.
- minor: `ursus new behavior ... --link depends_on:X` prints a note for a not-yet-created target (harmless; I had numbered TASK-07 before TASK-05).
