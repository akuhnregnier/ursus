# The server

## Constraints

### The server runs on SQLite and on PostgreSQL

Both are supported, also for changes to the stored data's layout.

## Decisions

### Entries deleted together are removed one by one

When the data layer is asked to delete several entries, it deletes each by itself instead of sending one statement for all.
Reason: with one statement, PostgreSQL did not delete the dependent rows correctly.
