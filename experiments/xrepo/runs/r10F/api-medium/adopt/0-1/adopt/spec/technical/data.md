# Data

## Decisions

### Records are identified by random UUIDs

Reason: identifiers can't be guessed or counted.

### The database is changed only by migrations

Every change to what is stored comes with a migration that the setup command applies.
Reason: existing installations keep their data when they are updated.
